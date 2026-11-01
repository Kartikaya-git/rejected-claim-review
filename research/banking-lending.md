# Banking and lending: problem search for the Tresata take-home

Research date: 31 Oct 2026. Everything labelled "fetched" or "measured" was done in this session. Anything else is labelled as a search snippet, memory, or reasoning.

## Bottom line

| Rank | Candidate | Who and what | Excluded | Real | Public data | AI needed | Ground truth | Exact part |
|---|---|---|---|---|---|---|---|---|
| 1 | APP scam or civil dispute | UK bank fraud-claims handler decides if a push-payment loss is a reimbursable scam or a private civil dispute, and records why | Pass | Pass | Reached. **Legal condition on storage** | Pass | Strong | Strong |
| 2 | Operative covenant on date T | Credit analyst needs the text of a covenant as it applied on a test date, across a base agreement and instruction-only amendments | Pass | Moderate | Pass, cleanest legally | Borderline pass | Strong (bank blacklines) | Strong |
| 3 | Section 75 and chargeback card claims | UK card issuer complaint handler decides liability on a disputed purchase | Pass | Pass | Reached. Same legal condition | Pass | Strong | Moderate |

**Recommendation:** take #1 if the storage condition can be handled (see "Legal condition"). If it cannot, take #2, which has no data-rights issue.

**Biggest open risk on #1:** in the newest regime, the ombudsman backed the bank in 91% of the escalated cases I sampled. The case for the tool cannot be "banks get this wrong". It has to be speed, consistency and the required written reasoning.

**Near miss worth knowing:** ABS waterfall compilation has the best architecture story of anything I found, and I reproduced a real report to the cent by hand. It failed on pain evidence, not on design.

---

## 1. Process map

| Process | Main steps | Steps done by humans today |
|---|---|---|
| Retail loan origination | Application, document collection, income and identity checks, credit pull, automated decision, manual underwriting, offer, closing | Reading payslips and bank statements, explaining exceptions, guideline and overlay interpretation, adverse-action reasons |
| SME loan origination | Lead, financial spreading, credit memo, collateral and lien search, committee, documentation | Spreading messy accounts, writing the memo, lien and ownership checks, committee judgement |
| Credit underwriting and monitoring (corporate) | Financial analysis, term negotiation, covenant setting, compliance certificate review, amendments and waivers | Reading definitions, checking add-backs, tracking amendments, watchlist judgement |
| Loan servicing | Boarding, billing, escrow, rate resets, pricing-grid changes, securitisation reporting | Boarding terms from documents, exception handling, trigger and waterfall checks |
| Collections and recoveries | Early arrears contact, hardship and forbearance, legal action, write-off, debt sale | Hardship assessment, call quality review, limitation checks |
| Trade finance | LC issuance, presentation, document examination, discrepancy notice, payment | Examining documents against LC terms, discrepancy calls, trade-based laundering review |
| KYC and AML | Onboarding, ownership mapping, screening, transaction monitoring, alert review, SAR filing | Ownership unpicking, alert disposition, adverse media reading, SAR narrative writing |
| Sanctions | List update, screening, alert review, block or release, reporting | Alert disposition, whitelist upkeep, lookbacks |
| Payments, fraud and disputes | Claim intake, card chargeback, Reg E or Section 75 handling, push-payment fraud reimbursement, inter-bank recovery | Fact finding, scam or dispute judgement, evidence assembly, reason writing |
| Complaints | Intake, classification, investigation, final response, ombudsman escalation | Investigation, outcome judgement, letter writing, regulator responses |

---

## 2. Kill list

Each candidate stops at the first failed gate. "Fetched" means I tried it this session. "Not tested" means the kill rests on reasoning or memory, and should be treated as weaker.

| Candidate | Failed gate | Reason |
|---|---|---|
| Income verification from payslips and statements | Public data | Real inputs are personal data. No legal public set. Not tested beyond reasoning |
| Guideline and overlay Q&A for mortgage underwriters | Excluded (close to a) | This is mapping published rules to internal policy, which is the assignment's own example |
| Adverse-action reason generation from HMDA | Public data | HMDA API returned Access Denied on one attempt from here. Reasons are a coded field, so code would likely win anyway |
| SBA or SME credit memo drafting | Public data | Applicant financials are private. Not tested |
| UCC lien stacking search for SME lenders | Public data | From memory, bulk state data is mostly paid. Not tested, so this kill is weak |
| Compute actual covenant ratio and compare to filed figure | Public data | Add-back inputs sit in compliance certificates, which are not filed. Only 1 of 6 readable 10-Ks stated an actual ratio, and that one was a net leverage figure alongside note guarantor disclosure. The rest stated limits only |
| Financial spreading | AI needed | Public companies have XBRL. Private company statements are not public. Not tested |
| Prime auto ABS delinquency trigger check | AI needed | Fifth Third Auto Trust 2023-1 defines the trigger as literally "5.28%". The test is one lookup plus one division. Code wins |
| ABS waterfall compiled from deal documents | Real | See near-miss section. Good design, weak evidence of suffering, Intex already fills this (memory) |
| Pricing-grid margin reset | AI needed | After one extraction, this is a table lookup |
| Time-barred debt check in collections | AI needed | A state-by-state table written once applies to everyone |
| Collections call quality review | Public data | Recordings are private. Not tested |
| LC document discrepancy checking | Public data | Pain is real (see below), but I found no public LC presentation set. ICC Docdex is behind login and UCP 600 text is paid. Vendors are already active (memory) |
| Trade-based laundering invoice review | Public data | Transaction documents are private. Not tested |
| SAR narrative drafting | Public data | SARs are confidential. Not tested |
| AML transaction alert triage | Public data | Only synthetic sets exist (memory). No real outcomes |
| Sanctions alert disposition | Public data | SDN list fetched, but it is only half the problem. Alert context and customer data are private, and no outcome labels exist |
| Invalidate cached false-positive dismissals when lists change | AI needed | Motivating case is real, see "Sanctions note". But invalidation keyed on list version is code |
| Ownership mapping from company registers | AI needed | Threshold logic over a graph. Not tested |
| Adverse media screening | Ground truth absent, crowded | No published answers, many vendors. Not tested |
| Chargeback reason-code mapping | Public data | Real dispute packets are private. Not tested |
| Reg E dispute handling from CFPB complaints | Public data | CFPB search API and bulk zip both returned Access Denied or 403 from here. Under the rule, "should exist" is a fail. Also well-trodden |
| CFPB complaint routing | Public data | Same block. Very well-trodden as a classification exercise |
| RBI Ombudsman outcome support (India) | Public data | The 2024-25 annual report is aggregate (13.34 lakh complaints). I could not confirm any case-level decisions are published. Would be the best India angle if they are |
| AFCA (Australia) version of #1 | Public data | Reuse terms look better than FOS, but I reached only the search page title, not a determination |
| Irish FSPO decisions | Public data | Known PDF URL returned an HTML page, so no sample reached |
| Motor finance commission complaints | AI needed | FOS keyword count since Aug 2025: 9 upheld, 1,613 not upheld. FOS says these cases have not been upheld. Near-uniform outcome means no judgement to model |
| Mortgage or loan irresponsible-lending complaints | Not pursued | Passes first gates (1,234 upheld, 5,143 not, from Jan 2025, keyword count). Dropped only to spend effort elsewhere. Fair to revisit |

**LC pain figures (search snippets, not opened):** a Brunel thesis says nearly 50% of first presentations are rejected. The Manzella Report says about 70% in surveys before UCP 600. ICC Briefing No. 3 exists but the excerpt cut off before its figure.

### Near miss: ABS waterfall compiler

An LLM would read the deal prose and emit a deal spec. A deterministic engine would run it each month. Each trustee report is then a published unit test.

**What I fetched:** Capital One Prime Auto Receivables Trust 2023-2, May 2026 10-D Exhibit 99.1, and the Fifth Third Auto Trust 2023-1 definitions.

**What I checked by hand on the Capital One report, all matching to the cent:**
- Class A-3 interest: 179,084,478.73 at 5.82%, 30/360, gives 868,559.72.
- Third principal allocation: notes A to C of 264,844,478.73 less adjusted pool 261,382,886.99 gives 3,461,591.74.
- Fourth allocation gives 11,270,000.00.
- Regular principal gives 2,820,208.29.
- The three sum to the reported 17,551,800.03 note paydown.

**Why it dies:**
- Evidence of pain is contested. The SEC said in 2010 that investors had to build their own programs, and proposed Python waterfall filings. A commenter called that "a solution in search of a non-existent problem". From memory, the 2014 final rules dropped the mandate. I did not verify that.
- Prime auto deals look templated, so per-issuer code may be enough.

It might revive for CMBS or CLOs, which I did not test.

### Sanctions note (relevant to Tresata's entity-resolution work)

OFAC's 13 Oct 2026 release fined Bank of America $11,662,930 for 475 apparent violations. Three of its failure modes are knowledge-staleness failures:
- An "alert suppression rule" auto-released alerts that matched criteria previously dismissed as false positives.
- A routing directory still contained newly blocked banks.
- Vendor list updates lagged by over a month in 2023.

It is a superb example for the brief's staleness question, even though the problem itself failed the gates. Source: https://ofac.treasury.gov/media/937231/download?inline

---

## 3. Survivor 1: APP scam or private civil dispute

### Problem

A customer pushes money to a roofer, a jeweller or an investment, then says they were scammed. The sending bank's handler must decide whether this is a reimbursable authorised push payment (APP) scam or a private civil dispute. The bank must decide fast and keep its reasoning.

### Why now

- Mandatory reimbursement began on 7 Oct 2024. Firms must reimburse within 5 business days, with a stop-the-clock option and an outcome within 35 business days.
- PSR guidance (24 Sep 2024) puts the burden of proof on the firm for a civil-dispute call, and requires an internal record of its reasoning (Hogan Lovells summary, PSR original not opened).
- The PSR is being merged into the FCA. I found no completion date.

### Gates

**Excluded: pass.** This applies rules to one customer's facts. It does not map a circular to internal policy.

**Real: pass.** Regulator data, not vendor claims.
- PSR dashboard: 82% of claims closed within 5 business days. Around 438,000 and 301,000 are the two headline claim counts.
- Q1 2026: 86,500 and 58,400. About a third drop out between the two numbers, and civil dispute is one named reason. The page labels these counts inconsistently: "reported, in scope" in one place, "in scope, reimbursable" in another. I did not find the civil-dispute share.
- FOS keyword count for "private civil dispute" since 7 Oct 2024: 424 upheld, 1,099 not upheld. That is about 1,500 cases escalated to an ombudsman.
- Forum evidence is thin. Filtering 100 top posts each from r/UKPersonalFinance, r/LegalAdviceUK and r/banking found no direct practitioner post. r/AML and several other AML or banking subreddits returned empty listings (full list in section 6).

**Public data: reached, with a legal condition (below).**
- Plain curl to FOS works, and each search result carries an outcome tag.
- 120 decisions downloaded (60 upheld, 60 not).
- Then every decision in a fair window, 1 Aug to 31 Oct 2026: 104 decisions, 22 upheld, 82 not.
- Decisions average about 14,600 characters.
- Read in full or part: DRN-6587981 (Barclays, roofer, £53,000 quote, not upheld), DRN-6335009 (Santander, cruise impostor, upheld), DRN-6648701 (NatWest, jewellery loan notes, upheld).

**AI needed: pass.** The decision turns on intent inferred from messy narrative. DRN-6587981 and DRN-6538358 are both roofing disputes against banks. The first was not upheld and the second was upheld, though I did not read the second's full reasoning.

Strongest argument against: use a checklist and a decision tree on structured fields such as "company active, work partly done, receiving account shows trading". In the new regime, always backing the bank scores 91% on escalated cases.

Does it beat the idea? Not for the judgement. Guidance names five factors, including communication, trading status and capability to deliver, and the same fact can point either way. It does beat any tool sold on raw accuracy.

**Ground truth: strong, and real.** Each decision gives a published outcome and written reasons, from an independent ombudsman.

**Exact part: strong.** Regime, scope, cap, excess and claim window are all deterministic.

### Measurements

Fair window, 1 Aug to 31 Oct 2026, same dispute type, 104 decisions. Regime tagged by keyword in the text.

| Regime named in decision | Upheld | Total | Bank overturned |
|---|---|---|---|
| CRM Code only (old voluntary code) | 13 | 22 | 59% |
| Reimbursement Rules only (new) | 6 | 69 | 9% |
| Both | 3 | 10 | 30% |
| Neither | 0 | 3 | 0% |

Fisher exact test on CRM-only against new-rules-only: p about 3.5e-6.

**Drift, FOS keyword counts, upheld share of "private civil dispute":**

| Period | Upheld | Not upheld | Share upheld |
|---|---|---|---|
| H1 2025 | 112 | 161 | 41% |
| H2 2025 | 143 | 338 | 30% |
| Q1 2026 | 71 | 221 | 24% |
| Q2 2026 | 26 | 198 | 12% |
| Jul 2026 | 11 | 44 | 20% |
| Aug 2026 | 14 | 50 | 22% |
| Sep to Oct 2026 | 8 | 32 | 20% |

**Regime can be exact.** A plain regex on the facts section, taking the earliest date and comparing with Oct 2024, agreed with the keyword regime tag in 63 of 66 decisions where it found a date. It found no date in 25 of 91, mostly new-rule cases. Two of the three misses had pre-October dates in new-rule decisions, so payment date needs proper extraction.

**Stale knowledge is visible.** 32 of 104 decisions from late 2026 still name a code replaced two years earlier, because the governing date is the payment date, not the decision date.

**Limits on these numbers:**
- Regime tags are keyword-based, and only spot-read.
- These are escalated cases only, not all claims.
- CRM and new-rule cases may differ in type. The gap may be selection and not the rule change, so do not claim the rules caused it.
- The FOS search is not strict phrase match. In the 120-case sample, 112 contained the exact phrase. All 104 in the window contained "civil dispute".
- The first 120-case sample was time-confounded (upheld ran back to March, not-upheld only to mid-August). That is why I resampled. Use only the window table.

### Sketch of the architecture

- **Code, versioned by effective date:** regime by payment date, scope exclusions (international, other payment systems, credit unions and similar), £85,000 cap, £100 excess, 13-month window, clocks. Never in the model.
- **Probabilistic:** extract dated facts from the claim narrative, then assess each guidance factor with cited evidence, or abstain.
- **Retrieval:** guidance and precedents tagged by regime. Retrieval filters on the regime the code selected, so a CRM precedent can never reach a new-rules case.
- **Human:** handler signs off. Output is the reasoning record the firm must keep. System recommends, never decides.
- **Staleness:** the cap went from £415,000 (Dec 2023) to £85,000. Hold rule parameters as dated rows, so a change is one row and old claims keep old values. A drift monitor on overturn rate by regime would flag approach changes.
- **Traceability:** every factor links to a span of the claim and a clause of the guidance.
- **Scoring:** feed only the facts section, hide findings, and report recall on overturned cases and false-confidence rate. Do not report accuracy, because the "always back the bank" baseline already scores 91% on new-rule cases.

### Weakest points

1. **Decisive evidence may be missing.** Receiving-bank account data decides many cases, and public decisions only summarise it. 40 of 120 mention it.
2. **Hindsight leakage.** The ombudsman wrote the facts knowing the outcome, so stripped facts still leak. Scores will flatter the model.
3. **Thin positive class** in the new regime: 6 of 69.
4. **Selection.** Banks' correct rejections that nobody appealed are invisible.

### Legal condition

The FOS legal policy allows download and print of extracts for personal use. It also says you "must not reproduce our copyright material, or store any part of this site in any other website (or public or private electronic retrieval system), without our prior permission". https://www.financial-ombudsman.org.uk/legal-policy

So a stored retrieval index or redistributed corpus needs permission. Your global rule is no legal risk, so I would not build one without it.

**Safe route for the take-home:**
- Link to decisions instead of copying them.
- Quote briefly with source.
- Use counts from the public search page.
- Write your own 10 synthetic test claims, which the brief already asks for.
- Or email FOS for permission (your call, I have not contacted anyone).

I am not a lawyer, and this is my plain reading of the page. I deleted the PDFs and extracted text I downloaded for this analysis.

### Commercial landscape

I found no tool specifically for this judgement, but my search was not exhaustive and vendors may have added it. Fraud detection is crowded. Post-claim adjudication looks less served. Label this as unverified.

### Sources

- PSR dashboard: https://www.psr.org.uk/information-for-consumers/app-scams-reimbursement-dashboard
- PSR PS25/5: https://www.psr.org.uk/media/rhelv4op/ps25-5-app-scams-reimbursement-consolidated-policy-statement-may-2025.pdf (snippet only)
- PSR consumer page: https://www.psr.org.uk/information-for-consumers/app-fraud-reimbursement-protections/ (snippet only)
- Hogan Lovells on guidance: https://www.hlc.com/en/publications/app-fraud-uk-psr-final-guidance-on-distinguishing-between-app-scam-claims-and-civil-disputes
- FOS search: https://www.financial-ombudsman.org.uk/businesses/resolving-complaint/ombudsman-decisions
- Decisions: https://www.financial-ombudsman.org.uk/decision/DRN-6587981.pdf, https://www.financial-ombudsman.org.uk/decision/DRN-6335009.pdf, https://www.financial-ombudsman.org.uk/decision/DRN-6648701.pdf
- Bratby on the Frontier evaluation: https://bratby.law/app-fraud-reimbursement-evaluation/ (snippet only)

---

## 4. Survivor 2: Operative covenant on date T

### Problem

A credit analyst asks what a covenant definition said on a given test date. The answer sits across a base agreement and a chain of amendments, many of which only give editing instructions. No clean current text exists unless someone builds it.

### Gates

**Excluded: pass.**

**Real: moderate.** No direct practitioner complaint found.
- r/LeveragedFinance gave one covenant-monitoring post (1she0l4, 3 upvotes). It only links to the author's profile and reads like market probing, so I give it no weight.
- Academic work (search snippets, papers not opened) shows definitions vary a lot. One study extracted EBITDA definitions from nearly 4,000 agreements. A Federal Reserve-linked paper found only 4,940 of 8,488 loan packages on BamSEC, which suggests collection itself is a bottleneck.
- S&P reports management leverage projections missed by a median 2.3x in year one, on 250 deals.
- Quantum Corp's term loan reached its Sixteenth Amendment in under five years.

**Public data: pass, and the cleanest here.** SEC EDGAR filings are public. Fetched:
- Core Molding First Amendment (Feb 2026), 12 KB.
- Quantum Sixteenth Amendment, 830 KB, with embedded conformed agreement.
- Calumet EX-10.3, which attaches a conformed copy as Annex A.
- 12 sampled 2026 amendments, 11 unique documents.
- 10-Ks for six borrowers.

**AI needed: borderline pass.** Strongest argument against: instructions follow patterns such as "hereby amended by deleting", so a parser plus string edits would work.

That argument is partly right, and it shapes the design. The LLM should only translate instructions into patch operations, and code should apply them. Language varies enough to need that step: full restatements, word-level swaps, schedule replacements, conditional effectiveness. Inference on what counts as the governing date also varies.

A commercial objection: Octus, 9fin and others offer covenant analysis (memory, not checked). The fresh angle is bitemporal text, not summary.

**Ground truth: strong and unusually clean.** Quantum's filing is a true blackline. Through the reader's HTML mode (`X-Return-Format: html`), it shows 989 strike tags and 1,095 underline tags. For example, "Conformed through the <strike>Fifteenth</strike><u>Sixteenth</u> Amendment". Strip the inserts and you have the before text. Strip the deletes and you have the after text. Those are real, published answers. Markdown mode loses this and merges the deleted and inserted words, so use HTML mode.

**Exact part: strong.** Patch application and date logic are deterministic and checkable to the character.

### Key measurements

- In the 11 unique 2026 8-K amendments sampled, none matched my pattern for an attached conformed copy, and 9 used "hereby amended" wording. The regex is crude, and some filers may attach conformed copies as separate exhibits, so treat this as a signal only.
- Signed date and effective date can differ. Core Molding signed on 10 Feb 2026 with effect from 31 Dec 2025, replacing "Consolidated Unfunded Capital Expenditures" with "Sustaining Capital Expenditures". So a 31 Dec test uses a definition that did not exist that day.
- Quantum's amendment takes effect only when conditions are met, not on signing.
- Actual ratios are rarely disclosed, so this candidate should target text, not the calculated ratio.

### Sketch

- LLM: instruction to patch operations, with span citations.
- Code: apply patches, keep a timeline of signed, effective and filed dates, answer "text as of T".
- Failure rule: if a patch target does not match exactly, stop and send to a human. An exact-match failure is a free uncertainty signal.
- Staleness: each new amendment is a new layer. Old layers stay, so past answers remain reproducible.
- Weakest point: instruction-only chains have no answer key. Blacklines test the mechanism, not every real chain. Unfiled side letters and waivers are invisible.

### Sources

- https://www.sec.gov/Archives/edgar/data/1026655/000102665526000003/firstamendmenttocreditagre.htm
- https://www.sec.gov/Archives/edgar/data/1026655/000102665526000003/debtamendment2026.htm
- https://www.sec.gov/Archives/edgar/data/0000709283/000119312526252718/d35173dex102.htm
- https://www.sec.gov/Archives/edgar/data/2013745/000201374524000025/clmt-20240930xex10d3.htm
- https://www.bauer.uh.edu/yerramilli/EBITDA_Addbacks.pdf (snippet only)
- https://law-economic-studies.law.columbia.edu/sites/default/files/content/DeFontenay%20et%20al_Contractual%20Complexity%20in%20Debt%20Agreements%20The%20Case%20of%20EBITDA_Draft_May%202021.pdf (snippet only)
- https://www.spglobal.com/ratings/en/research/articles/240327-leveraged-finance-adding-up-ebitda-addback-study-shows-moderate-improvement-in-earnings-projection-accuracy-13045496 (snippet only)

---

## 5. Survivor 3: Section 75 and chargeback card claims

### Problem

A UK card issuer's complaint handler must decide if the issuer owes a customer under Section 75 of the Consumer Credit Act, and if it handled chargeback properly.

This is a sibling of #1 on the same corpus and has the same legal condition. It is a separate problem, but not a separate data bet.

### Gates

**Excluded: pass.**

**Real: pass.** FOS keyword counts for `"section 75" chargeback`, banking sector: 811 upheld, 2,796 not upheld, all time. From May to Oct 2026: 65 upheld, 384 not (14.5%).

**Public data: reached.** 100 decisions fetched and keyword-scanned (50 upheld, 50 not, most recent), both labelled by FOS. Same copyright condition.

**AI needed: pass.** "Misrepresent" appears in 78 of 100. A debtor-creditor-supplier link appears in 30 of 100. Judgement on breach or misrepresentation is more common than the mechanical tests. This is keyword presence only, not a measure of what decided each case.

Strongest argument against: the exact gates may knock out enough cases that the remainder is small. I did not measure that. It should be measured before choosing this one.

**Ground truth: strong.** Same as #1.

**Exact part: moderate.** Cash price limits, the debtor-creditor-supplier chain and scheme time limits. DRN-6076508 turned on a sub-£100 item (search snippet).

### Why it ranks third

The law is stable, so the staleness story is weak, and that is a question Tresata weights. It is more ordinary than #1, and adjudication support may already exist inside complaint-handling vendors (not checked).

Sources: https://www.financial-ombudsman.org.uk/decision/DRN-6076508.pdf, https://www.financial-ombudsman.org.uk/decision/DRN-6268123.pdf

---

## 6. Method notes and what I did not do

- **FOS access:** plain curl worked, at under one request per second. `robots.txt` does not disallow decision PDFs.
- **Blocked this session:** CFPB API, CFPB bulk file, HMDA API (Access Denied). SEC raw HTML with the suggested User-Agent (403, so all EDGAR reads went through the reader). AFCA (403 by curl). One 10-K (AeroVironment) and one Inotiv attempt failed in the reader, so I sampled others.
- **Reddit:** only listings and one post read. r/AML, r/antimoneylaundering, r/FinancialCrime, r/CommercialBanking, r/Banking_India and r/creditanalysts returned empty. I read titles, mostly, so "no practitioner post" means none in top-100 filters, not none anywhere.
- **Exa:** not used. CAclubindia: not used, because no banking candidate here depended on it.
- **Not checked:** PSR primary guidance text (404 at my guessed URL), vendor coverage for any survivor, and whether the Frontier evaluation addresses civil disputes.
- **Not done:** no model was trained. Every percentage above is a count from public search or keyword scan.
