# AI-Assisted Review of Rejected Health Insurance Claims

**Given a rejected Indian health insurance claim, this tool says whether the insurer's stated reason holds up, and which clause and evidence that rests on.**

**Try it:** [rejected-claim-review.streamlit.app](https://rejected-claim-review.streamlit.app/). Upload the PDFs of any case in [examples/sample_cases](examples/sample_cases), paste a free API key from [console.groq.com](https://console.groq.com), and click **Run Review**. If the app has been idle, it may take a minute to wake up.

A Claims Advisor gives it the rejection letter, policy, certificate, hospital record and application form. It returns one of three Verdicts: **Reason Supported**, **Reason Not Supported** or **Cannot Tell**. The tool prepares evidence, and the advisor decides.

**Jurisdiction:** India. **Rejection reasons covered:** Pre-Existing Disease and Waiting Period only. **Status:** prototype, built for the Tresata take-home, using public and synthetic data only.

## What a Review looks like

This is real output from a synthetic example:

```text
First-pass review, not advice or a decision.

Rejection reason: Waiting Period
Clause in question: 4.2 Specific illness waiting period
Verdict: Reason Not Supported
Why: The Waiting Period is 24 months, with 12 months of credit, so it ends on 2024-01-15. Admission was on 2024-06-10, so it was complete.
Clause relied on: "24 months of continuous cover have passed" (policy_wording)
Next step: The Waiting Period appears complete on these dates. Ask the insurer to confirm the dates it used.
Conditions for the rejection to hold:
  True: No waiver applies
  True: The cited clause covers this illness
  False: The Waiting Period had not ended at admission
Decided by: period_not_ended
```

The Verdict comes from fixed rules in code, not from the LLM. The dates are calculated by code, and every quote must appear word for word in its source document. If evidence is missing or fails a check, the answer is Cannot Tell.

## Sample cases to review

[examples/sample_cases](examples/sample_cases) has ten complete claim files, with no API key needed to read them. Each folder holds the PDFs a Claims Advisor would have, plus the tool's saved Review in `review_output.txt`. All ten share one [5-page policy wording](examples/sample_cases/Sahyog_Family_Health_Plan_policy_wording.pdf).

**Everything here is synthetic.** The insurer, hospital, doctors and customers are fictional, and every page says so. Expected results were set before the run.

How to read the table:

| Column | Meaning |
|---|---|
| Expected | The right answer, decided when the case was written, before the tool ran on it |
| Tool | What the tool actually said in its live run, saved in that folder's `review_output.txt` |
| Match | **Yes:** the Verdict and the reason behind it both matched. **Verdict only:** the Verdict matched, but the tool reached it a different way. **No:** the Verdict was wrong |

| Case | What happens | Expected | Tool | Match |
|---|---|---|---|---|
| [1](examples/sample_cases/case_1_waiting_period_with_credit) | Kidney stone surgery rejected under the 24 month wait. The certificate has a 12 month credit the letter ignores | Reason Not Supported | Reason Not Supported | Yes |
| [2](examples/sample_cases/case_2_pre_existing_supported) | Diabetic foot ulcer inside the 36 month wait | Reason Supported | Reason Supported | Yes |
| [3](examples/sample_cases/case_3_waiver_in_certificate) | A certificate endorsement waives the wait for this condition | Reason Not Supported | Reason Not Supported | Yes |
| [4](examples/sample_cases/case_4_unrelated_illness) | Appendicitis rejected because the patient has diabetes | Reason Not Supported | Cannot Tell | **No** |
| [5](examples/sample_cases/case_5_missing_application_form) | Non-disclosure rejection with no application form | Cannot Tell | Cannot Tell | Yes |
| [6](examples/sample_cases/case_6_accident_exception) | Hip replacement rejected, but the clause does not apply to an accident | Reason Not Supported | Reason Not Supported | Yes |
| [7](examples/sample_cases/case_7_second_reason) | Waiting Period fails on credit, but the letter also says late intimation | Cannot Tell | Cannot Tell | Yes |
| [8](examples/sample_cases/case_8_any_reason_exception) | No fixed checklist. Plastic surgery rejected, but it follows burns | Reason Not Supported | Reason Not Supported | Yes |
| [9](examples/sample_cases/case_9_any_reason_no_problem) | No fixed checklist. Cosmetic surgery, and the rejection looks right | Cannot Tell, no problem found | Cannot Tell, on unsettled checks | Verdict only |
| [10](examples/sample_cases/case_10_any_reason_date_check) | No fixed checklist. Rejected as late, but submitted 15 days after discharge. The LLM does the date arithmetic | Reason Not Supported | Reason Not Supported | Yes |

**Result: 9 of 10 Verdicts, one live run each, and in case 9 the Verdict matched by a different route. Cases 1 to 6 ran on `qwen/qwen3.8-27b`, and cases 7 to 10 on `openai/gpt-oss-120b`, because the free limit ran out.** Generated checks have run on only three cases, on two clauses, and what they generate varies between runs. In case 4 the tool found all the evidence, but the model answered "unclear" on whether appendicitis is linked to diabetes, so it refused rather than guessed. An earlier run of case 1 exposed two bugs, which were fixed before this run, so these five are not an unseen test, and I wrote both the cases and their expected results.

To run them yourself with your own free key:

```bash
CLAIM_REVIEW_MODEL=qwen/qwen3.8-27b PYTHONPATH=src .venv/bin/python examples/run_sample_cases.py
```

To rebuild the PDFs, run `.venv/bin/python examples/make_sample_cases.py`. You can also upload any case's PDFs on the Review Screen.

## How it works

This is a **modified multi-hop RAG pipeline**. As in RAG, the LLM answers from retrieved source text, not from memory. Unlike standard RAG, a fixed checklist drives the queries, retrieval works on numbered clauses with exact lookup and a reference hop, the LLM only answers narrow questions with quotes, and code decides the Verdict.

1. A fixed **Evidence Checklist** sets what must be checked for each rejection reason.
2. Policies are split by numbered clause. Exact codes and cited clauses are looked up first, then keyword and embedding search are combined with Reciprocal Rank Fusion.
3. The illness treated, plus its other names, refines later searches. A required item that is not found gets one retry, with a stop check.
4. The LLM answers narrow reading questions with quotes. Code reads dates and month counts from those quotes, and any quote not found in its source is rejected.
5. Code works out fixed **Conditions** as True, False or Unknown. Any False gives Reason Not Supported, all True gives Reason Supported, and anything else gives Cannot Tell, so the LLM never decides the Verdict. One open Condition asks whether the clause has an exception that applies, and a letter with a second, unchecked reason cannot end in Reason Not Supported.
   Any other rejection reason gets checks generated from the cited clause. They can raise a problem, but they can never say Reason Supported, because they are not tested. In these checks the LLM may calculate dates, and its working is shown, so those results are not repeatable.
6. The Claims Advisor accepts or corrects the Review.

The design is in [SPEC.md](SPEC.md), the vocabulary in [CONTEXT.md](CONTEXT.md), the decisions in [docs/adr](docs/adr), and the diagrams in [docs/DIAGRAM.drawio](docs/DIAGRAM.drawio).

## Run it

Requires Python 3.12 and [uv](https://docs.astral.sh/uv/).

```bash
uv venv .venv
uv pip install --python .venv/bin/python -e ".[dev,app]"
```

Add a free API key in a local file, which git ignores. The default provider is Groq, in `.groq_key`. To use another, set `CLAIM_REVIEW_PROVIDER` to `gemini`, `cerebras` or `openrouter`, with a matching `.gemini_key`, `.cerebras_key` or `.openrouter_key`.

Run a synthetic example. Add `--json` to see every Checklist Item:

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

**Model:** `openai/gpt-oss-120b` on Groq's free tier by default, which falls back to smaller models when its daily allowance runs out. The sample cases used `qwen/qwen3.8-27b`. The first example above came from whichever model was available. Other free providers are set up in the code but were not fully tested. A real policy Review makes about 15 calls and takes a few minutes, and the first run also embeds the policy, which can take several minutes on a laptop.

Policy PDFs are not in this repo. Download a public policy wording and put its path in `policy_wording` in the JSON case. The evaluation used wordings from [this public dataset](https://huggingface.co/datasets/rohitsar567/insurance-bot-data).

## Examples tested

| Test | Data | Result |
|---|---|---|
| Automated tests | Saved answers, no LLM | All pass |
| Two synthetic cases, three live runs each | Synthetic | 6 of 6 reached the expected Verdict and table row, before later changes |
| Live Reviews on real policies | Real wordings, synthetic letter and records | Niva Bupa and HDFC reached the expected Verdict. Care and New India ended in Cannot Tell on their last stronger-model run |
| Clause retrieval, 30 checks on 6 policies | Real wordings | Hybrid found all 30. Single methods scored 28 on a rough pattern check that wrongly marked one correct clause as a miss |
| 6 Link-Following Tests | Real wordings, synthetic traps | Our evidence contained what was needed in 6 of 6, plain chunk retrieval in 2 of 6 |
| 10 sample claim files, complete PDFs | Synthetic | 9 of 10 Verdicts matched. See Sample cases above |
| 4 demo Reviews on real award facts, small fallback model | Real 2015 awards, names removed | All 4 ended in Cannot Tell. None was wrong, but none gave an answer, because reworded quotes failed the exact-match check |
| 1 demo Review, `gemini-3.6-flash` | Real 2015 award | Cannot Tell. The run then hit that model's limit of 20 requests a day |
| 16 Judgement Tests from real ombudsman awards | Real 2015 awards, names removed | **Not run as a test.** Cases and expected answers are saved in [evaluation](evaluation), and the 11 frozen cases remain unseen |

The Link-Following Tests check retrieval only, and the traps were written for this project. The retry and illness-name steps were tested with saved answers, not in a measured live run.

## Where it fails

- **Tested so far on made-up claims.** On 5 real ombudsman cases, an early version with weaker free models answered Cannot Tell every time, never wrong but never right. The Judgement Tests were not run, so there is no accuracy figure yet. Those demo runs came before the fixes used in the sample cases.
- **Medical judgement can come back unclear.** In sample case 4 the tool gave Cannot Tell on a case a person would settle easily, because the model would not rule out a link between two illnesses.
- **Weaker models fail.** A smaller Groq model paraphrased quotes, so the checks rejected them and Reviews ended in Cannot Tell. An untuned run of `gemini-3.5-flash-lite` got 1 of 4 tuning Verdicts right.
- **The exact-quote check is strict.** It protects against invented evidence, but with weaker models it turns many answers into Cannot Tell. A rejected quote once led to a wrong "no earlier condition". That was fixed, so a rejected answer now gives Cannot Tell.
- **A real quote can have the wrong meaning.** In one run the model used a real 36 month clause in place of the cited 24 month one, because the code had not shown it the letter. Checks cannot catch every such case, so a person reviews each result.
- **The same question can give different answers,** even at temperature 0.
- **Rules are not fully confirmed.** The 60 month Moratorium and the 30 September 2024 deadline come from a copy of the circular. The 36 month look-back rests on an insurer note, and the older figures partly on press. See the Rule Store.
- **Fairness decisions are missed.** Ombudsmen can rule on fairness, such as condoning a short break in cover. The Conditions return Cannot Tell there.
- **Scans do not work.** Only text PDFs and pasted text are read.
- **Free-tier limits are tight.** Long policies use up daily token allowances quickly.

## Data and privacy

Only public documents and synthetic data are used. Test cases come from public ombudsman awards with names removed, and no insurer PDFs are stored here. Awards are linked to their source. A real deployment would need private hosting and customer consent, because hospital records are sensitive and could not go to a free cloud LLM.
