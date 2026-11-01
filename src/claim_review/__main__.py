import json
import os
import sys
from dataclasses import asdict
from pathlib import Path

from claim_review.models import CustomerFile
from claim_review.pipeline import review_claim
from claim_review.reader import DEFAULT_PROVIDER, PROVIDERS, LlmReader, ReaderError, load_api_key


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python -m claim_review <customer_file.json>", file=sys.stderr)
        return 2
    data = json.loads(Path(sys.argv[1]).read_text())
    customer_file = CustomerFile(**{k: v for k, v in data.items() if k in CustomerFile.__dataclass_fields__})
    try:
        provider = PROVIDERS[os.environ.get("CLAIM_REVIEW_PROVIDER", DEFAULT_PROVIDER)]
        reader = LlmReader(provider, load_api_key(provider), os.environ.get("CLAIM_REVIEW_MODEL"))
        review = review_claim(customer_file, reader)
    except ReaderError as error:
        print(error, file=sys.stderr)
        return 1
    print("First-pass review, not advice or a decision. A Claims Advisor must accept or correct it.")
    print(json.dumps(asdict(review), indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
