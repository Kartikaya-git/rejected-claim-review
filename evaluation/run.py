"""Runs Judgement Tests and baselines. Every answer is cached, so a rerun costs nothing."""
import hashlib
import json
import sys
from dataclasses import asdict, dataclass, replace
from pathlib import Path

from claim_review.models import Answer, CustomerFile
from claim_review.pipeline import review_claim
from claim_review.reader import DEFAULT_PROVIDER, PROVIDERS, LlmReader, ReadingQuestion, load_api_key

HERE = Path(__file__).parent
CACHE = Path("data/answer_cache.json")
PLAIN_PROMPT = """You review a rejected Indian health insurance claim using only these documents.

{documents}

Is the insurer's stated reason supported by these documents? Reply with one JSON object and nothing else:
{{"verdict": "Reason Supported" | "Reason Not Supported" | "Cannot Tell", "reason": "one sentence"}}"""


class CachedReader:
    def __init__(self, reader, cache: dict):
        self.reader, self.cache = reader, cache

    def _key(self, question, passages) -> str:
        text = question.text + "".join(p.source + p.text for p in passages) + self.reader.models[0]
        return hashlib.sha256(text.encode()).hexdigest()

    def answer(self, question: ReadingQuestion, passages) -> Answer:
        key = self._key(question, passages)
        if key not in self.cache:
            self.cache[key] = asdict(self.reader.answer(question, passages))
            CACHE.write_text(json.dumps(self.cache))
        return Answer(**self.cache[key])


def customer_file(case: dict) -> CustomerFile:
    fields = ("rejection_letter", "policy_wording", "policy_certificate", "hospital_summary", "application_form")
    return CustomerFile(**{name: case[name] for name in fields})


def plain_llm(case: dict, reader: LlmReader, cache: dict) -> dict:
    documents = "\n\n".join(f"{k}: {case[k]}" for k in ("rejection_letter", "policy_wording", "policy_certificate", "hospital_summary", "application_form"))
    prompt = PLAIN_PROMPT.format(documents=documents)
    key = hashlib.sha256((prompt + reader.models[0]).encode()).hexdigest()
    if key not in cache:
        reply = reader.transport({"model": reader.models[0], "temperature": 0, "messages": [{"role": "user", "content": prompt}]})
        content = reply["choices"][0]["message"]["content"]
        cache[key] = json.loads(content[content.index("{"): content.rindex("}") + 1])
        CACHE.write_text(json.dumps(cache))
    return cache[key]


def run(which: str) -> dict:
    provider = replace(PROVIDERS[DEFAULT_PROVIDER], fallback_models=())
    reader = LlmReader(provider, load_api_key(provider))
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    cases = [c for c in json.loads((HERE / "cases.json").read_text()) if c["set"] == which]
    results = []
    for case in cases:
        print(f"Running {case['id']}", file=sys.stderr, flush=True)
        review = review_claim(customer_file(case), CachedReader(reader, cache))
        plain = plain_llm(case, reader, cache)
        verdict = review.verdict.value if review.verdict else "Reason Not Covered"
        results.append({
            "id": case["id"], "expected": case["expected_verdict"], "expected_rows": case["expected_rows"],
            "verdict": verdict, "row": review.table_row, "plain_llm": plain["verdict"], "plain_reason": plain.get("reason"),
            "next_step": review.next_step, "transition_flag": review.transition_flag,
            "items": [{"id": i.id, "status": i.status.value, "value": i.value, "quote": i.quote, "note": i.note} for i in review.items],
        })
    return {"model": reader.models[0], "results": results}


def score(results: list[dict], key: str) -> str:
    return f"{sum(r[key] == r['expected'] for r in results)}/{len(results)}"


if __name__ == "__main__":
    which = sys.argv[1]
    output = run(which)
    path = HERE / "results" / f"{which}.json"
    path.write_text(json.dumps(output, indent=2))
    rows = output["results"]
    print(f"Model {output['model']}")
    print(f"Tool {score(rows, 'verdict')}  Plain LLM {score(rows, 'plain_llm')}  Always Customer wins {sum(r['expected'] == 'Reason Not Supported' for r in rows)}/{len(rows)}")
    print(f"Reason match {sum(r['row'] in r['expected_rows'] for r in rows)}/{len(rows)}  Cannot Tell {sum(r['verdict'] == 'Cannot Tell' for r in rows)}/{len(rows)}")
    for r in rows:
        missing = [i["id"] for i in r["items"] if i["status"] != "Found" and i["id"] not in ("waiver", "continuity_credit_months", "moratorium_clause", "ped_definition")]
        print(f"{r['id']:4} expected {r['expected']:21} tool {r['verdict']:21} {str(r['row']):6} plain {r['plain_llm']:21} {missing}")
