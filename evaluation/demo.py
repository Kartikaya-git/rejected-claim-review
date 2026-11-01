"""A small demo on real award facts: shows Reviews, and is not an accuracy test. Prints one line per case."""
import json
import os
import sys
import time
from pathlib import Path

from claim_review.models import CustomerFile
from claim_review.pipeline import review_claim
from claim_review.reader import DEFAULT_PROVIDER, PROVIDERS, LlmReader, load_api_key
from claim_review.summary import format_summary

HERE = Path(__file__).parent
DEMO_CASES = ("T5", "T1", "T3", "T2")
GAP_SECONDS = float(os.environ.get("CLAIM_REVIEW_GAP", "0"))


def main() -> None:
    provider = PROVIDERS[os.environ.get("CLAIM_REVIEW_PROVIDER", DEFAULT_PROVIDER)]
    key = load_api_key(provider)
    reader = LlmReader(provider, key, os.environ.get("CLAIM_REVIEW_MODEL"))
    if GAP_SECONDS:
        send = reader.transport

        def spaced(payload):
            time.sleep(GAP_SECONDS)
            return send(payload)

        reader.transport = spaced
    cases = {c["id"]: c for c in json.loads((HERE / "cases.json").read_text())}
    fields = ("rejection_letter", "policy_wording", "policy_certificate", "hospital_summary", "application_form")
    report = [f"# Demo on real award facts\n\nModel: `{reader.models[0]}`. Untuned. Facts from public ombudsman awards, names removed.\n"]
    for number, case_id in enumerate(DEMO_CASES, start=1):
        case = cases[case_id]
        print(f"case {number}/{len(DEMO_CASES)} {case_id}: started", flush=True)
        started = time.time()
        review = review_claim(CustomerFile(**{f: case[f] for f in fields}), reader)
        verdict = review.verdict.value if review.verdict else "Reason Not Covered"
        print(f"case {number}/{len(DEMO_CASES)} {case_id}: {verdict}, row {review.table_row}, expected {case['expected_verdict']} ({time.time() - started:.0f}s)", flush=True)
        report.append(f"## {case_id}\n\n**Rejection letter:** {case['rejection_letter']}\n\n**Ombudsman outcome maps to:** {case['expected_verdict']}\n\n```text\n{format_summary(review)}\n```\n")
        (HERE / "results" / "demo.md").write_text("\n".join(report))
    print("demo finished", flush=True)


if __name__ == "__main__":
    main()
