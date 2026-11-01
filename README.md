# Rejected Health Claim Review

A first-pass review tool for rejected Indian health insurance claims, built for the Tresata take-home assignment.

A Claims Advisor gives it the Customer File, and it checks whether the insurer's stated reason holds up against the policy and the customer's documents. It returns **Reason Supported**, **Reason Not Supported** or **Cannot Tell**, with quotes, date checks and the rule used. The tool prepares evidence, and the advisor decides.

**Jurisdiction:** India. **Rejection reasons covered:** Pre-Existing Disease and Waiting Period only. **Status:** prototype, using public and synthetic data only.

## How it works

1. A fixed **Evidence Checklist** sets what must be checked for each rejection reason.
2. Policies are split by numbered clause. Exact codes and cited clauses are looked up first, then keyword and embedding search are combined with Reciprocal Rank Fusion.
3. The illness treated, plus its other names, refines later searches. A required item that is not found gets one retry, with a stop check.
4. The LLM answers narrow reading questions with quotes. Code reads dates and month counts from those quotes, and any quote not found in its source is rejected.
5. A fixed **Verdict Table** in code gives the Verdict, so the LLM never decides it.
6. The Claims Advisor accepts or corrects the Review.

The design is in [SPEC.md](SPEC.md), the vocabulary in [CONTEXT.md](CONTEXT.md), the decisions in [docs/adr](docs/adr), and the diagrams in [docs/DIAGRAM.drawio](docs/DIAGRAM.drawio).

## Run it

Requires Python 3.12 and [uv](https://docs.astral.sh/uv/).

```bash
uv venv .venv
uv pip install --python .venv/bin/python -e ".[dev,app]"
```

Add a free API key in a local file, which git ignores. The default provider is Groq, in `.groq_key`. To use another, set `CLAIM_REVIEW_PROVIDER` to `gemini`, `cerebras` or `openrouter`, with a matching `.gemini_key`, `.cerebras_key` or `.openrouter_key`.

Run a synthetic example:

```bash
PYTHONPATH=src .venv/bin/python -m claim_review examples/waiting_period_synthetic.json
```

Open the Review Screen:

```bash
PYTHONPATH=src .venv/bin/streamlit run app.py
```

Run the tests, which use saved answers and need no key:

```bash
.venv/bin/python -m pytest
```

**Model:** `openai/gpt-oss-120b` on Groq's free tier. Other free options are set up in the code but were not fully tested. A real policy Review makes about 15 calls and takes a few minutes, and the first run also embeds the policy, which can take several minutes on a laptop.

Policy PDFs are not in this repo. Download a public policy wording and put its path in `policy_wording` in the JSON case. The evaluation used wordings from [this public dataset](https://huggingface.co/datasets/rohitsar567/insurance-bot-data).

## Examples tested

| Test | Data | Result |
|---|---|---|
| Automated tests | Saved answers, no LLM | All pass |
| Two synthetic cases, three live runs each | Synthetic | 6 of 6 reached the expected Verdict and table row |
| Live Reviews on real policies | Real wordings, synthetic letter and records | Niva Bupa and HDFC reached the expected Verdict. Care and New India ended in Cannot Tell on their last stronger-model run |
| Clause retrieval, 30 checks on 6 policies | Real wordings | Hybrid found all 30. Single methods scored 28 on a rough pattern check that wrongly marked one correct clause as a miss |
| 6 Link-Following Tests | Real wordings, synthetic traps | Our evidence contained what was needed in 6 of 6, plain chunk retrieval in 2 of 6 |
| 16 Judgement Tests from real ombudsman awards | Real 2015 awards, names removed | **Not run.** Cases and expected answers are saved in [evaluation](evaluation) |

The Link-Following Tests check retrieval only, and the traps were written for this project. The retry and illness-name steps were tested with saved answers, not in a measured live run.

## Where it fails

- **Accuracy is unmeasured.** The Judgement Tests were not run, so there is no accuracy figure on real cases.
- **Weaker models fail.** A smaller Groq model paraphrased quotes, so the checks rejected them and Reviews ended in Cannot Tell. An untuned run of `gemini-3.5-flash-lite` got 1 of 4 tuning Verdicts right.
- **A rejected quote can change a Verdict.** In that Gemini run, a rejected quote led to "no earlier condition" and a wrong Reason Not Supported. Missing evidence should give Cannot Tell more often than it does now.
- **A real quote can have the wrong meaning.** The model once gave a 12 month credit as the Waiting Period. A guard catches that case, but not all such errors.
- **The same question can give different answers,** even at temperature 0.
- **Rules are not fully confirmed.** The 60 month Moratorium and the 30 September 2024 deadline come from a copy of the circular. The 36 month limits rest on an insurer note and press, and the older figures partly on press. See the Rule Store.
- **Fairness decisions are missed.** Ombudsmen can rule on fairness, such as condoning a short break in cover. The Verdict Table returns Cannot Tell there.
- **Scans do not work.** Only text PDFs and pasted text are read.
- **Free-tier limits are tight.** Long policies use up daily token allowances quickly.

## Data and privacy

Only public documents and synthetic data are used. Test cases come from public ombudsman awards with names removed, and no insurer PDFs are stored here. Awards are linked to their source. A real deployment would need private hosting and customer consent, because hospital records are sensitive and could not go to a free cloud LLM.
