# Rejected Health Claim Review: Spec

Vocabulary follows [CONTEXT.md](CONTEXT.md). Design decisions are in [docs/adr](docs/adr).

**Jurisdiction:** India. **Status:** ready for tickets.

## Problem Statement

A Claims Advisor at an insurance broker helps the broker's own Customers pursue rejected health insurance claims. When a claim is rejected, the Advisor must work out whether the insurer's stated Rejection Reason holds up. To do that, they read the rejection letter, a long policy wording, the policy certificate and the hospital records, then cross-check them.

This is slow and easy to get wrong. The relevant facts sit in different documents and in clauses that do not always point to each other. A waiver in a certificate or an add-on that shortens a Waiting Period is easy to miss. Regulator limits such as the Moratorium also change over time, so the right answer can depend on dates.

India saw about 3.26 crore health claims in FY2024-25, with about 8% rejected, which is roughly 7,000 rejections a day. Reported ombudsman figures say most health complaints concern rejected claims. Those figures come from secondary coverage and must be confirmed against primary reports before they appear in the brief. We have no measure of Advisor time spent per claim.

## Solution

A first-pass Review tool for the Claims Advisor. The Advisor gives it the Customer File, and it returns a Verdict: Reason Supported, Reason Not Supported, or Cannot Tell. The Verdict is based only on the Customer File, so the tool never says that the insurer is right or wrong.

Each Review shows the Evidence Checklist, with every Checklist Item either found with its quote and location, or marked Not Found. It also shows exact date checks, the Rule Versions used, any Transition Flag, every Condition with its result, what decided the Verdict, and a suggested next step such as asking the insurer for the evidence it relied on.

The Claims Advisor then accepts or corrects the Review. That Advisor Decision is the only output used with a Customer. The tool prepares evidence, the Advisor decides, and the broker stands behind the decision.

## User Stories

### Starting a Review

1. As a Claims Advisor, I want to upload a rejection letter, policy wording, policy certificate and hospital summary, so that the tool can review the whole Customer File.
2. As a Claims Advisor, I want to optionally add the application form, so that declarations can be checked when I have it.
3. As a Claims Advisor, I want to paste text instead of uploading a file, so that I can use content I already have in text form.
4. As a Claims Advisor, I want the tool to tell me when a file has no readable text, so that I know a scan was not read rather than assuming it was checked.
5. As a Claims Advisor, I want a Review to still run when a document is missing, so that I can see what can be concluded and what is lacking.
6. As a Claims Advisor, I want the tool to identify the Rejection Reason from the letter, so that I do not have to classify it first.
7. As a Claims Advisor, I want any Rejection Reason reviewed, and to be told when its checks were generated and not tested, so that I know how far to rely on the Review.

### Evidence

8. As a Claims Advisor, I want every Checklist Item for the Rejection Reason to be looked for on every Review, so that nothing is skipped.
9. As a Claims Advisor, I want each found item to show its quote, document and location, so that I can check it in seconds.
10. As a Claims Advisor, I want missing items shown as Not Found, so that I can see what evidence is absent.
11. As a Claims Advisor, I want the tool to look for waivers and reductions in the certificate and add-ons, so that a hidden term is not missed.
12. As a Claims Advisor, I want continuity benefits and Moratorium to be checked, so that long continuous cover is taken into account.
13. As a Claims Advisor, I want clauses located by exclusion code when one exists, so that exact references are found reliably.
14. As a Claims Advisor, I want clauses found even when worded differently across insurers, so that the tool works across policies.
15. As an auditor, I want a quote shown only if it matches the source text exactly, so that no invented wording appears in a Review.

38. As a Claims Advisor, I want a required item searched once more with different wording when it is Not Found, so that a policy's unusual phrasing does not end a Review early.
39. As a Claims Advisor, I want the illness searched under its other names, so that a medical term in the records can match the everyday term in a policy.
40. As an auditor, I want each Checklist Item to show what was searched and what came back, so that I can follow how the evidence was found.

### Judgement and Verdict

16. As a Claims Advisor, I want the tool to answer narrow Reading Questions with quotes, so that I can see the basis of each judgement.
17. As a Claims Advisor, I want the tool to say "unclear" when the documents do not settle a Reading Question, so that uncertainty is not hidden.
18. As a Claims Advisor, I want cover length and waiting periods calculated exactly, so that date arithmetic can be trusted.
19. As a Claims Advisor, I want to see each Condition and which one decided, so that I understand why the Verdict was reached.
20. As a Claims Advisor, I want Cannot Tell to name what is missing or unclear, so that I know what to ask for next.
21. As a Claims Advisor, I want a suggested next step on each Review, so that I can act on it quickly.
22. As a Claims Advisor, I want the language of the Review to avoid saying the insurer is right or wrong, so that it does not overstate what the Customer File shows.
23. As an auditor, I want the same Reading Question answers and dates to always produce the same Verdict, so that Reviews are repeatable.

### Changing rules

24. As a Claims Advisor, I want each Review to show the Rule Versions it used, so that I know which rules applied.
25. As a Claims Advisor, I want the Rule Version chosen by the claim's dates, so that older claims are not judged by newer rules.
26. As a Claims Advisor, I want a Transition Flag when the Verdict would change under another applicable Rule Version, so that I check that claim carefully.
27. As a maintainer, I want to add a Rule Version without changing old ones, so that earlier Reviews stay reproducible.
28. As a maintainer, I want to add a checklist for a new Rejection Reason, so that scope can grow without a new system.

### Human decision

29. As a Claims Advisor, I want to accept or correct a Review, so that the decision remains mine.
30. As a Claims Advisor, I want a clear notice that this is a first-pass review and not advice or a decision, so that nobody mistakes its status.
31. As a broker, I want each Advisor Decision recorded, so that there is a record of who decided what.

### Evaluation

32. As an assignment reviewer, I want results on unseen cases run once, so that the score has not been tuned to the answers.
33. As an assignment reviewer, I want Judgement Test results compared with baselines, so that I can see if the tool adds value.
34. As an assignment reviewer, I want Link-Following Test results compared with plain retrieval, so that I can see if the search design works.
35. As an assignment reviewer, I want every failure explained by where it broke, so that I can judge the system's weak points.
36. As an assignment reviewer, I want synthetic material labelled, so that I know what is real.
37. As an assignment reviewer, I want each test case to link to its public source, so that I can check it.

## Implementation Decisions

### Modules

- **Document Reader:** turns text PDFs and pasted text into text with locations, and reports a file with no readable text as unreadable. There is no OCR.
- **Policy Index:** splits a policy wording by its numbered clauses, keeping clause number and page, and records any exclusion codes. This is the only place that knows how a policy is structured.
- **Evidence Finder:** given a Checklist Item and the Customer File, returns candidate passages. Exact code lookup runs first, then clause references are followed, then keyword and local embedding search are combined with Reciprocal Rank Fusion. Each Checklist Item keeps a fixed keyword query and a fixed semantic query.
- **Evidence Checklists:** one fixed checklist per Rejection Reason, kept as data.
- **Reader:** the only module that calls the LLM. It answers Reading Questions from candidate passages and returns an answer, a quote and a source, or "unclear".
- **Quote Verifier:** confirms each quote appears word for word in its source. A failed quote makes the item Not Found.
- **Date Checker:** performs all date and month calculations in code.
- **Rule Store:** dated Rule Versions, one record per rule and period, each with its source.
- **Conditions:** fixed Conditions per Rejection Reason, each True, False or Unknown from evidence, answers and date checks. One small rule turns them into a Verdict. No LLM is involved.
- **Review Pipeline:** the single entry point. It takes a Customer File and returns a Review.
- **Evaluation Runner:** runs test cases through the Review Pipeline and baselines, and writes the report.
- **Review Screen:** a small Streamlit page for uploading a Customer File, viewing the Review and recording an Advisor Decision.

### Pre-Existing Disease Evidence Checklist

1. Rejection Basis
2. Policy definition of Pre-Existing Disease
3. Exclusion clause and its Waiting Period
4. Moratorium clause
5. Continuity benefit from earlier cover
6. Waiver or reduction in the certificate or add-ons
7. Cover start date and any break in cover
8. Illness treated and admission date
9. Condition recorded before cover, with its latest date
10. Whether the illness is that condition or its complication
11. What the application form declared

### Waiting Period Evidence Checklist

1. Waiting Period clause and the illnesses it lists
2. Length of the Waiting Period
3. Continuity benefit from earlier cover
4. Waiver or reduction in the certificate or add-ons
5. Cover start date and any break in cover
6. Illness treated and admission date

### Reading Questions (initial set)

- Which Rejection Reason does the letter state, and which clause does it cite?
- What illness was treated?
- When do the records first mention the condition?
- Is the illness the same as, or a complication of, the earlier condition?
- Does the illness fall under the cited clause?
- Was the condition declared on the application?
- Does this passage waive or reduce the Waiting Period?

### Condition rules

- Any False Condition gives Reason Not Supported, even if others are Unknown. All True gives Reason Supported, which means these checks found no problem, not that the rejection is proven right. Anything else gives Cannot Tell.
- Every Rejection Reason has one open Condition, that no exception in the clause applies, because fixed Conditions cannot list every exception a policy may state.
- If the letter gives a separate reason this tool does not check, a Reason Not Supported becomes Cannot Tell and names that reason.
- A required Checklist Item Not Found, or an answer "unclear" or rejected, makes the Conditions that need it Unknown, and each Unknown Condition gives a next step.
- Each Condition is named, so a Review can cite the one that decided. The current Conditions are in the code.
- A fraud allegation gives Cannot Tell, because only established evidence can settle it.
- A diagnosis or treatment older than the Look-Back Limit gives Reason Not Supported.
- The Moratorium applies only where the Rejection Basis is non-disclosure. It does not end an exclusion in itself.
- A waiver that applies to the illness gives Reason Not Supported.
- Moratorium or Waiting Period completed by exact date check gives Reason Not Supported.
- For Pre-Existing Disease, no evidence in the Customer File that the condition came before cover gives Reason Not Supported, with a next step to request the evidence relied on.
- Otherwise, if the Waiting Period has not passed and the illness falls under the clause, the result is Reason Supported.
- The rows above are a starting point. They are tuned only on the tuning cases, then frozen.

### Search refinement

The Evidence Checklist decides what must be checked. Refinement only changes how an item is found.

1. **From earlier answers, in code:** once the illness treated is known, it is added to the searches that depend on it.
2. **Illness Aliases, one LLM call per Review:** other names for the illness are added to those searches. Aliases only guide search, so the quote check still applies.
3. **Retry Hop:** if a required item is Not Found, the LLM writes one query for that gap and the search runs once more, excluding clauses already seen. Optional items do not retry, because Not Found is normal for them.
4. **Stop check:** if the retry returns no new clauses, it stops with no further LLM call.

Every item records a Search Trace. An open-ended LLM loop was rejected, because a model that decides it has enough can skip a waiver check, and its cost has no fixed limit.

### Other decisions

- Evidence is gathered from a fixed checklist, not by an agent ([ADR 0001](docs/adr/0001-checklist-led-evidence-gathering.md)).
- The LLM answers Reading Questions and the Conditions decide ([ADR 0002](docs/adr/0002-llm-answers-code-decides.md)).
- A Rejection Reason with no fixed checklist gets Generated Checks: the LLM lists up to 5 facts the cited clause needs, and each goes through the same search, quote and validation steps, with the rejection letter as context only. Always-run checks cover fraud, waivers and clause exceptions. Here the LLM may calculate dates, and its working is kept on the Review. A False gives Reason Not Supported. All True gives Cannot Tell, because Generated Checks are not tested and can never clear the insurer.
- A new Rejection Reason needs a new checklist, Reading Questions and Conditions, not a new pipeline.
- Python. Free Groq model for the Reader by default, named in the README, with the provider swappable. A long rate-limit wait moves to the next model rather than sleeping, and results must record which model answered. Local embedding model. API keys are read from untracked local files.
- The Rule Store records each rule's source and how strong that source is. The 60 month Moratorium, and the 30 September 2024 deadline for existing products, come from the Master Circular of 29 May 2024. The Regulations themselves were not read, so the 36 month look-back rests on an insurer note, and the 96 month Moratorium rests on press.
- The Waiting Period is the number in the policy wording. The tool does not change it to a regulator limit.
- A Transition Flag is raised when admission falls between 1 April and 30 September 2024 and the Verdict differs between Rule Versions.
- The Reader can see context documents for a question, such as the rejection letter, but a quote can only come from that item's own sources.
- Code reads dates and month counts out of the quote, so the LLM only points at text. If a quote holds several values, the LLM's choice must match one of them. An answer that fails is asked once more.
- Each Review opens with a plain summary built by code: rejection reason, clause in question, Verdict, why, clause relied on, next step. The Conditions are a detail.
- An answer that fails its evidence check counts as unknown, so it gives Cannot Tell rather than a false absence.
- Advisor Decisions are stored in a simple local file.
- The public repo holds no insurer PDFs and no real names. Sources are linked, and test cases are anonymised.

## Testing Decisions

### What makes a good test

Tests check external behaviour: given a Customer File, what Review comes out. They do not check internal function calls or prompts.

### Seams

- **Primary seam: the Review Pipeline.** Almost all tests go through this one entry point: Customer File in, Review out.
- **LLM boundary.** Automated tests replace the Reader's LLM call with recorded answers, so they are fast, free and repeatable. Live model runs happen only in the Evaluation Runner.

The exact checks, Quote Verifier and Conditions get direct tests only where the pipeline cannot easily reach all their cases, such as month boundaries.

### Automated behaviour tests

- Waiting Period not passed, illness covered: Reason Supported.
- Waiver in the certificate: Reason Not Supported.
- Waiting Period or Moratorium passed: Reason Not Supported.
- Required item missing, or a Reading Question unclear: Cannot Tell.
- Fabricated quote: item becomes Not Found.
- Rejection Reason with no fixed checklist: Generated Checks, and never Reason Supported.
- Unreadable file: reported, items Not Found.
- Older claim uses the older Rule Version, and a contested date raises a Transition Flag.

There is no prior art, because this is a new codebase.

### Evaluation

**Judgement Tests, from real ombudsman awards and consumer commission orders:**

- 4-5 tuning cases, then 10-12 frozen unseen cases, chosen and saved before any run, and run once.
- A balanced mix of cases where the Customer won and where the insurer won. Prefer cases after the 2019 exclusion standardisation.
- Input is the case's facts, Rejection Reason and quoted clause, with the conclusion removed.
- Mapping: Customer won matches Reason Not Supported, insurer won matches Reason Supported. Cannot Tell is scored separately.
- Baselines: "the Customer always wins", and one plain LLM call.

**Link-Following Tests, 5-6 cases:**

- Real policy wordings plus labelled synthetic certificates or letters, each with a planted trap.
- Include at least one case where the records and policy use different names for an illness, and one where a required clause uses unusual wording.
- Baseline: plain fixed-size chunk retrieval.

**Report:** Verdict match, reason match, Cannot Tell rate, baseline comparison, trap catch rate, and each failure classified as document reading, retrieval, Reading Question, Verdict Table, or a case decided on fairness. Any change after the frozen run is reported as a change, and the original result stays in the report.

## Out of Scope

- Tested, fixed checklists for Rejection Reasons other than Pre-Existing Disease and Waiting Period, such as room rent, hospitalisation need and late intimation
- Life, motor and travel insurance
- Fraud detection
- Cashless approval
- Medical advice, or judging whether treatment was appropriate
- Filing or drafting complaints, and any contact with insurers
- Customer-facing output
- OCR, scanned documents and photos
- Other countries
- Production deployment, login and storage of real Customer data

## Further Notes

- **Limited view:** the tool sees only the Customer File. Insurer-Only Evidence such as an investigator's report can overturn a Review, which is why next steps can ask for it.
- **Weakest point:** a Reading Question answered wrongly with a real quote gives a neat, cited, wrong Review.
- **Fairness:** ombudsmen and commissions may decide on fairness or on facts outside the policy. The Conditions will miss these, and they should appear as failures.
- **Case limits:** the test input is a summary from an award or order, not the original documents, so results may not carry over to real files.
- **Old cases:** most awards are from 2015 or earlier, before the 2019 exclusion standardisation. They are judged against their own period.
- **Broker role:** the broker code of conduct requires reasonable assistance to clients in pursuing claims. Paid claims consultancy may be limited, so the brief should describe the broker's own clients only.
- **Privacy:** a real system would handle sensitive health data and could not send it to a free cloud LLM. Production would need private deployment and Customer consent. How the DPDP Rules apply to brokers is unconfirmed.
- **Other jurisdictions:** the engine stays, while the Rule Store, checklists, Conditions and appeal routes change.
- **Before citing:** confirm the IRDAI claim figures, the ombudsman complaint share, the 2024 rules, and Indian Kanoon's terms of use.
