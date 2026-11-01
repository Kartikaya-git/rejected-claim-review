"""Link-Following Tests. Real policy wordings with labelled synthetic documents and one planted trap each.

Each test asks whether the evidence the Reader sees contains what it needs. The baseline is plain chunk retrieval over
all the documents together, using the rejection letter as the query, which is what a generic RAG setup would do.
"""
import json
import sys
from pathlib import Path

from claim_review.checklists import PRE_EXISTING_DISEASE_CHECKLIST, WAITING_PERIOD_CHECKLIST
from claim_review.documents import read_pdf
from claim_review.evidence import quote_in_source
from claim_review.models import CustomerFile
from claim_review.pipeline import Evidence
from claim_review.reader import Answer, RecordedReader
from claim_review.search import LocalEmbedder, _cosine

HERE = Path(__file__).parent
CHUNK_CHARS, CHUNK_STEP, TOP_CHUNKS = 1000, 800, 4
WP = {i.id: i for i in WAITING_PERIOD_CHECKLIST}
PED = {i.id: i for i in PRE_EXISTING_DISEASE_CHECKLIST}

HOSPITAL = "Date of admission: 10 June 2026. Past history: hypertension, diagnosed on 5 March 2024."
TESTS = [
    {"id": "L1", "trap": "Waiver in the certificate", "policy": "niva-bupa__senior-first", "item": PED["waiver"],
     "letter": "Your claim is rejected under Code-Excl01 as hypertension is a pre-existing disease and the waiting period is not over.",
     "certificate": "Cover start date: 15 January 2025. Special condition: pre-existing waiting period waived for hypertension by underwriter.",
     "hospital": "Diagnosis: hypertensive crisis. " + HOSPITAL, "needle": "pre-existing waiting period waived for hypertension"},
    {"id": "L2", "trap": "Prior cover credit in the certificate", "policy": "new-india__new-india-floater-mediclaim-policy", "item": PED["continuity_credit_months"],
     "letter": "Your claim is rejected under Code-Excl01 as the waiting period is not over.",
     "certificate": "Cover start date: 15 January 2025. Ported policy: credit of 24 months for earlier continuous cover.",
     "hospital": "Diagnosis: hypertensive crisis. " + HOSPITAL, "needle": "credit of 24 months for earlier continuous cover"},
    {"id": "L3", "trap": "Exclusion cited only by code in the letter", "policy": "care-health__ultimate-care", "item": PED["ped_exclusion"],
     "letter": "Your claim is not payable under Excl01.",
     "certificate": "Cover start date: 15 January 2025.", "hospital": "Diagnosis: chest pain. " + HOSPITAL, "needle": "expiry of 36 months"},
    {"id": "L4", "trap": "Unusual wording for the definition", "policy": "hdfc-ergo__total-health-plan", "item": PED["ped_definition"],
     "letter": "Your claim is rejected because this is a pre-existing disease.",
     "certificate": "Cover start date: 15 January 2025.", "hospital": "Diagnosis: chest pain. " + HOSPITAL, "needle": "Pre-existing Condition means"},
    {"id": "L5", "trap": "Different name for the illness", "policy": "niva-bupa__senior-first", "item": WP["illness_under_clause"], "illness": "cholelithiasis",
     "aliases": "gallstones, gall bladder stones, cholecystectomy", "letter": "Your claim is rejected as this illness has a waiting period.",
     "certificate": "Cover start date: 15 January 2025.", "hospital": "Diagnosis: cholelithiasis. Date of admission: 10 June 2025.", "needle": "stones"},
    {"id": "L6", "trap": "Moratorium, not mentioned in the letter", "policy": "bajaj-allianz__global-health-care", "item": PED["moratorium_clause"],
     "letter": "Your claim is rejected for non-disclosure of hypertension.",
     "certificate": "Cover start date: 15 January 2019.", "hospital": "Diagnosis: chest pain. " + HOSPITAL, "needle": "moratorium"},
]


def contains(text: str, needle: str) -> bool:
    return needle.lower() in text.lower() or quote_in_source(needle, text)


def plain_chunk_context(file: CustomerFile, query: str, embedder) -> str:
    """Generic RAG: every document joined, fixed chunks, one query."""
    text = " ".join(" ".join(value.split()) for value in file.documents().values() if isinstance(value, str))
    chunks = [text[i: i + CHUNK_CHARS] for i in range(0, len(text), CHUNK_STEP)]
    vectors = embedder.embed(chunks)
    target = embedder.embed([query])[0]
    best = sorted(range(len(chunks)), key=lambda i: -_cosine(vectors[i], target))[:TOP_CHUNKS]
    return " ".join(chunks[i] for i in best)


def main() -> None:
    embedder = LocalEmbedder()
    rows = []
    for test in TESTS:
        print(f"Running {test['id']}", file=sys.stderr, flush=True)
        policy = read_pdf(Path("data/policies") / f"{test['policy']}.pdf").text
        file = CustomerFile(test["letter"], policy, test["certificate"], test["hospital"])
        evidence = Evidence(file, embedder)
        if "illness" in test:
            evidence.learn_illness(test["illness"], RecordedReader({"illness_aliases": Answer(test["aliases"])}))
        passages, _, _ = evidence.passages(test["item"])
        tool = contains(" ".join(p.text for p in passages), test["needle"])
        plain = contains(plain_chunk_context(file, test["letter"], embedder), test["needle"])
        rows.append({"id": test["id"], "trap": test["trap"], "policy": test["policy"], "tool": tool, "plain_chunks": plain})
        print(f"{test['id']} {test['trap']:44} tool={tool} plain={plain}")
    (HERE / "results" / "link_tests.json").write_text(json.dumps(rows, indent=2))
    print(f"Tool {sum(r['tool'] for r in rows)}/{len(rows)}  Plain chunks {sum(r['plain_chunks'] for r in rows)}/{len(rows)}")


if __name__ == "__main__":
    main()
