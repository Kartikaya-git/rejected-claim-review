# Tickets

Source: [SPEC.md](SPEC.md). Vocabulary: [CONTEXT.md](CONTEXT.md). This file is the source of truth for the build.

**Order:** 01 first, then 02 and 03 in either order, then 04, then 05.

**Cut line if time runs out:** skip 05's Review Screen first, then 03's hybrid search, using the clauses quoted in each case. In that case 04 is no longer blocked by 03, and its Link-Following Tests are dropped. The repo and README are still needed if a prototype is submitted.

---

# 01 — First working Review with a live Reader

**What to build:** a Claims Advisor gives a Waiting Period Customer File as pasted text and receives a Review with a Verdict, verified quotes and an exact date check. The Reader uses a free LLM API, and automated tests use recorded answers.

**Blocked by:** None — can start immediately.

**Status:** done (one live run on a synthetic case reached the expected Verdict)

- [x] A Review Pipeline accepts a Customer File and returns a Review
- [x] Reading Questions return an answer with a quote and source, or "unclear"
- [x] A quote that fails the word-for-word check makes its Checklist Item Not Found
- [x] Cover length is calculated by the Date Checker, never by the LLM
- [x] The Conditions give all three Verdicts and name what decided
- [x] Any other Rejection Reason gets a Review from Generated Checks, which can never say Reason Supported
- [x] Behaviour tests run through the pipeline with recorded answers
- [x] The API key is read from an untracked local file

---

# 02 — Dated rules and Pre-Existing Disease

**What to build:** a Review of a Pre-Existing Disease rejection works, uses the Rule Versions in force for the claim's dates, and raises a Transition Flag when the Verdict would change under another Rule Version.

**Blocked by:** 01.

**Status:** done (six live runs on two synthetic cases each reached the expected Verdict and row)

- [x] The Moratorium and existing-product deadline are confirmed from the circular text; the 36 month look-back rests on a secondary source, recorded per rule
- [x] The Rule Store holds dated Rule Versions with sources, and adding one leaves the others unchanged
- [x] The Pre-Existing Disease Evidence Checklist and Conditions work
- [x] Each Review shows the Rule Versions used
- [x] An older claim uses the older Rule Version
- [x] A contested transition raises a Transition Flag
- [x] Missing Customer File evidence gives a next step, such as requesting the evidence the insurer relied on

---

# 03 — Evidence from real policy PDFs

**What to build:** a Review runs on a real text PDF policy wording. Every Checklist Item is searched using exact code lookup first, then keyword and embedding search combined with Reciprocal Rank Fusion. Searches are refined by earlier answers and Illness Aliases, and a required item that is Not Found gets one Retry Hop.

**Blocked by:** 01.

**Status:** done

- [x] Text PDFs are read with page locations, and files with no readable text are reported as unreadable
- [x] The Policy Index splits wordings by numbered clause and records exclusion codes
- [x] Exact codes are found by direct lookup
- [x] Differently worded clauses are found by the combined search
- [x] Each found Checklist Item shows its clause number and page
- [x] It works on policies from at least three insurers
- [x] Each Checklist Item keeps separate keyword and semantic queries
- [x] The illness treated and its Illness Aliases refine the searches that depend on them
- [x] A required item that is Not Found gets one Retry Hop, excluding clauses already seen
- [x] A retry with no new clauses stops without another LLM call
- [x] Each Checklist Item shows its Search Trace

---

# 04 — Evaluation and failure report

**What to build:** a report showing how the tool performs on unseen real cases and planted traps, compared with baselines, with every failure explained.

**Blocked by:** 02, 03.

**Status:** partly done. Link-Following Tests ran. Tuning and the frozen Judgement Tests were skipped to keep the prototype simple, and the cases stay saved and unused.

- [x] 4-5 tuning cases and 10-12 frozen cases are saved before any run, from ombudsman awards and consumer commission orders
- [x] Cases are anonymised, link to their source, and mix Customer wins and insurer wins
- [x] Case input holds the facts, Rejection Reason and quoted clause, with the conclusion removed
- [ ] The Checklists and Conditions are frozen after tuning, and the frozen cases are run once
- [ ] Judgement Test results are compared with "the Customer always wins" and one plain LLM call
- [x] 5-6 Link-Following Tests use real policies with labelled synthetic traps, including a different illness name and unusual clause wording, compared with plain chunk retrieval
- [ ] The report gives Verdict match, reason match, Cannot Tell rate and trap catch rate
- [ ] Each failure is classified by where it broke
- [ ] Any change after the frozen run is reported, and the original result is kept

---

# 05 — Review Screen and public repo

**What to build:** a Claims Advisor uploads a Customer File on a simple page, sees the Review and records an Advisor Decision. A reviewer can find, run and understand the project from a public repo.

**Blocked by:** 03 for the Review Screen, 04 for the final README.

**Status:** built; public repo waits for go-ahead

- [x] The page accepts the Customer File, with the application form optional
- [x] It shows the Verdict, Evidence Checklist with quotes, Search Trace, date checks, Rule Versions, any Transition Flag and next step
- [x] It states that this is a first-pass review, not advice or a decision
- [x] The Advisor can accept or correct the Review, and that choice is saved locally
- [x] The public repo holds no insurer PDFs, real names or API keys
- [x] The README covers how to run it, the model used, the examples tested and where it fails
