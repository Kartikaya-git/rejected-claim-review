# Accounting, audit and financial reporting: problem search for the Tresata take-home

Research date: 31 Oct 2026.

## Bottom line

| Rank | Survivor | Who | REAL | PUBLIC DATA | AI NEEDED | GROUND TRUTH | EXACT PART |
|---|---|---|---|---|---|---|---|
| 1 | Non-GAAP adjustment reviewer, checked against SEC staff letters | SEC reporting manager or reviewer at a listed company, before an earnings release or 10-K goes out | Pass (strong) | Pass, fetched | Pass, for about a third of comments | Strong, but positive-only | Strong |
| 2 | Single audit finding reviewer: is this finding really new, and does the corrective plan address the cause? | Federal or pass-through audit-resolution staff with a six-month deadline | Pass (GAO, strong; forums, weak) | Pass, about 150k rows fetched | Pass, narrowly | Partial | Strong |
| 3 | Principal-vs-agent (gross vs net) judgement check | Technical accountant or audit senior | Pass | Pass, thin corpus | Pass (strong) | Good, but only about 30 deep cases | Weak |

**Recommendation:** build #1. It gives the cleanest split between exact and probabilistic work, and it has real published answers. It also has a concrete staleness story. #2 is the more original choice, and it holds the most surprising result, but a sceptic can get closer to "code wins" there.

**Most surprising finding:** of 30 findings that auditors coded "not a repeat" but that looked like a prior-year finding, about half (16) read as the same-program problem recurring. That implies about 4-8% of "new" findings are not new. The basis is one rater reading snippets, so treat it as a lead (see Survivor 2).

## How to read this report

- **Measured:** counts come from queries I ran. Where a number comes from a sample, the sample is stated.
- **Search-hit counts:** EDGAR full-text counts are file hits. One letter can appear as both a .pdf and a .txt, so the number of letters is lower.
- **Hand labels:** I made them. Nobody with audit experience has checked them.
- **Process map:** the "human steps" column is general domain knowledge, not sourced evidence.
- **Vendor claims:** labelled as such, and none were tested.
- **Not reached or not tested:** listed in the final section.

---

## 1. Process map

| Process | Main steps | Human steps today | Could AI help? |
|---|---|---|---|
| Record-to-report and month-end close | Sub-ledger close, journals and accruals, reconciliations, intercompany, flux review, consolidation | Judgemental accruals, clearing reconciling items, writing variance explanations, sign-off | Flux commentary, reconciling-item triage. Data is private |
| Revenue recognition (ASC 606 / Ind AS 115) | Contract review, performance obligations, price allocation, timing, principal-vs-agent, memo | Reading contracts, judging control, writing memos | Yes: reading contracts, drafting and challenging judgement |
| Lease accounting (ASC 842 / Ind AS 116) | Lease abstraction, classification, discount rate, schedules, footnote | Abstraction, modifications, rate judgement | Abstraction yes. The calculations are code |
| External audit: planning | Materiality, risk assessment, understanding controls | Risk judgement, scoping | Assist only. Inputs are private |
| External audit: sampling and evidence | Sample design, vouching, confirmations, working papers | Selecting items, inspecting documents, concluding | Sample maths is code. Vouching could use AI, but documents are private |
| External audit: tie-outs | Ticking numbers in the filing to source and to each other | Manual ticking, cross-referencing | Partly: narrative numbers |
| Going concern | Forecast review, covenants, management plans, disclosure | Challenging forecasts, judging "substantial doubt" | Assist only. Forecasts are private |
| Key/critical audit matters | Selecting matters from audit committee communications, drafting | Selection, wording | Drafting only. Inputs are private |
| Internal audit | Annual plan, fieldwork, findings, action tracking, follow-up | Chasing evidence, writing findings, checking closure | Finding quality, follow-up |
| Statutory reporting and disclosure | Drafting 10-K/annual report, disclosure checklist, non-GAAP tables, earnings release, legal review | Drafting, checklist completion, judging whether disclosure and adjustments comply | Yes: review of free text against guidance |
| XBRL tagging | Mapping facts to taxonomy, extensions, validation | Tag selection, extension decisions, annual taxonomy roll-forward | Yes, but crowded |
| Regulator inspections (PCAOB, NFRA) | File selection, findings, remediation by firms | Inspecting working papers, firm remediation | Limited: working papers are not public |
| *Added:* SEC comment-letter process | Staff letter, company reply, follow-up, closure | Drafting technical replies, revising filings | Yes: a rare public record of real judgement |
| *Added:* Single Audit resolution (US federal grants) | Auditor reports findings, auditee files a corrective action plan, agency issues a management decision within six months, next audit follows up | Reading each finding and plan, deciding whether it is sustained and adequate, chasing repeats | Yes: judgement on free text across years |
| *Added:* India: CARO and FRRB review | Auditor reports clause by clause, FRRB reviews sampled statements | Cross-checking clauses to notes | Partly |

---

## 2. Kill list

Each candidate stops at the first failed gate.

| Candidate | Gate failed | Reason |
|---|---|---|
| Map new PCAOB/NFRA inspection themes into a firm's audit methodology | EXCLUDED (a) | This is regulator text mapped to internal policy, with an auditor instead of a bank. |
| Review working papers against inspection themes | PUBLIC DATA | Working papers are not public. NFRA reports are reachable ([list](https://nfra.gov.in/document-category/inspection-reports/)), but they contain findings, not files. pcaobus.org returned a bot check, which I did not try to get past. |
| Bank and account reconciliation matching | PUBLIC DATA | No public ledgers; matching is mostly code anyway. Reasoned, not searched. |
| Journal entry anomaly testing | PUBLIC DATA | Real general ledgers are not public. Reasoned, not searched. |
| Flux commentary drafting | PUBLIC DATA | Trial balances and the reasons behind them are private. MD&A is only a polished proxy. |
| Audit sample selection | AI NEEDED | Monetary-unit and attribute sampling are maths. One rule applies to everyone. |
| CAM/KAM drafting | PUBLIC DATA | Published CAMs are outputs. The inputs are private. Not fetched. |
| Going concern prediction | AI NEEDED | The judgement rests on private forecasts, and the public signal is largely ratios. Staff letters citing ASC 205-40 are rare: 52 hits since 2023. No model tested. |
| Filing tie-out (MD&A numbers to statements) | REAL | My search found no practitioner evidence. Published-error labels are also weak: of 83 10-K/A "typographical error" hits, I opened 4. Three corrected an exhibit consent, an engineer's consent or an audit opinion, and one gave no match. |
| Related-party completeness | PUBLIC DATA | Text is reachable, but the failure case, an undisclosed party, is not visible publicly. 406 "Item 404" hits, not read. |
| Internal audit finding quality | PUBLIC DATA | Published municipal audit reports probably exist, but I did not reach any. The follow-up pain is absorbed into Survivor 2. |
| Lease abstraction | Not gated, dropped | Crowded and already well known. Footnotes give only totals, not per-lease answers. Not tested further. |
| Full ASC 606 five-step from contracts | Narrowed | Too broad. Reduced to Survivor 3. |
| XBRL tag selection | AI NEEDED (mostly) | See note below. |
| CARO clause vs notes check | Parked | See note below. |

**XBRL tagging: survives data, fails on freshness.** The strongest argument against AI wins for most facts: a repeat filer can reuse last year's tags. That is my reasoning, not a measurement. Ground truth is huge and I reached it (`companyconcept` JSON through jina). It is also well trodden: [FiNER-139](https://arxiv.org/abs/2203.06482) covers about 1.1M sentences, and [FNXL](https://arxiv.org/abs/2306.03723) covers 2,794 labels. Per a search summary I did not check against the papers, FiNER reached 82.1 micro-F1 and FNXL 75.84 micro-F1 and 47.54 macro-F1. A fresh angle would be facts with no prior-year tag, such as a new ASU. The new elements in [ASU 2025-12 miss the 2026 taxonomy](https://www.xbrl.org/news/fasb-updates-development-taxonomy-for-codification-improvements/), which is a neat staleness case. I did not test this angle.

**CARO: alive but ranked below the top 3.** The India angle is attractive, and the data is reachable: I fetched the [Infosys 2024-25 report](https://www.infosys.com/investors/reports-filings/annual-report/annual/documents/infosys-ar-25.pdf) (369 pages), including Annexure B clause (vii) on statutory dues. [FRRB publishes non-compliance observations](https://frrb.icai.org/wp-content/uploads/2023/02/Non-compliances-observed-in-the-Ind-AS-Financial-Statements-pertaining-to-CARO-2016-Feb.-23-1.pdf). There are two problems. The clause list is fixed for everyone, which helps the argument for code. The part of the FRRB article I read also names no companies, so I found no scoreable answers.

**Useful NFRA detail for a staleness argument.** The [Religare Finvest order](https://cdnbbsr.s3waas.gov.in/s3e2ad76f2326fbc6b56a45a56c59fafdb/uploads/2025/01/202608061682830703.pdf) now opens with a note that it is stayed by the Delhi High Court and is not currently enforceable. Any system treating published orders as settled knowledge would be wrong without changing a word of its index.

---

## 3. Survivor 1: Non-GAAP adjustment reviewer (recommended)

### Problem

Before an earnings release or 10-K goes out, an SEC reporting manager must decide whether each non-GAAP adjustment is defensible for *this* company. An example is whether "restructuring" or "exiting a product" is a normal cost of running the business. Getting it wrong draws an SEC staff comment and can force the company to change a metric investors already follow.

### REAL: pass

- **Regulator-derived evidence (law firm and Big 4 summaries, not vendors):** MD&A and non-GAAP measures lead the topics in [EY's review](https://www.ey.com/content/dam/ey-unified-site/ey-com/en-us/technical/accountinglink/documents/ey-secru28204-251us-09-11-2025.pdf) and in the [Harvard governance summary](https://corpgov.law.harvard.edu/2026/01/14/matters-to-consider-for-the-2026-annual-meeting-and-reporting-season-disclosure-developments/). Rankings differ by method, and volumes fell in 2025.
- **Academic:** [Jo & Yang (2020)](https://research.polyu.edu.hk/en/publications/sec-comment-letters-on-firms-use-of-non-gaap-measures-the-determi/) found that recipients are more likely to drop these measures afterwards. I read the abstract only.
- **Primary:** "normal, recurring, cash operating expenses" appears in 222 file hits on staff letters since Dec 2022.
- **Gap:** I found no forum thread from people doing this work. The r/Accounting, r/Big4 and r/CPA top-post lists were noise. Reddit search is blocked, so this is an absence in a narrow listing, not evidence of no pain.

### PUBLIC DATA: pass, fetched

| Item | What I got |
|---|---|
| EDGAR full-text API, forms=UPLOAD, "non-GAAP", 2023 to Oct 2026 | 2,702 file hits |
| Comment letters | 45 random letters, from 219 unique letters in the first 400 relevance-ordered hits. All 45 retrieved through jina |
| Company replies | Replies found for 12 of 12 letters traced |
| Closing letters | 6 read: Topgolf, ADM, Rockwell, ARKO, UEIC, Marqeta |
| Earnings release | [Topgolf Callaway Q4 2023 EX-99.1](https://www.sec.gov/Archives/edgar/data/837465/000083746524000011/earningsreleaseq42023.htm), full text |
| Structured numbers | XBRL `companyconcept` for Diebold through jina (plain curl to that endpoint returned 404) |
| Rulebook | [SEC non-GAAP C&DIs](https://www.sec.gov/corpfin/non-gaap-financial-measures.htm), page reads "Last Update: December 13, 2022" |

### What staff actually comment on

From the 45 letters I split out 130 non-GAAP-related comments and gave each one label by regex, first match wins. This is rough, and it runs on a relevance-ordered pool.

| Type | Comments | Letters | Nature |
|---|---:|---:|---|
| Prominence | 33 | 23 | Mostly code |
| Normal, recurring cost | 27 | 22 | Judgement |
| Reconciliation | 26 | 20 | Mostly code |
| Other | 16 | 13 | Mixed |
| Individually tailored measure | 11 | 10 | Judgement |
| Per share / liquidity | 6 | 5 | Mostly rule |
| Tax effect | 5 | 5 | Mostly rule |
| "Non-recurring" labelling | 3 | 3 | Exact + judgement |
| Label | 2 | 2 | Judgement |
| Misleading, other | 1 | 1 | Judgement |

A wider regex that also matches any "100.01" citation found 23 of the 45 letters touching normal-recurring. A separate regex found 8 of 45 raising "total segment" measures outside the segment note, which is a recent pattern.

### AI NEEDED: pass

**Strongest argument against AI:** prominence and reconciliation are about 45% of comments (59 of 130) and can be checked by code. A counter over XBRL can flag recurring charges. Experienced reviewers and counsel already do the rest.

**Does it beat the idea? No, but it shrinks it.** It takes about half the workload away from the LLM, which is the right design. What remains is judgement by the rule's own wording. [Question 100.01](https://www.sec.gov/corpfin/non-gaap-financial-measures.htm) says the answer "depends on a company's individual facts and circumstances". It adds that staff consider the adjustment's relation to the company's operations, revenue generating activities, business strategy, industry and regulatory environment. No single rule can be written from that. The December 2022 revision is covered by [WilmerHale](https://www.wilmerhale.com/en/insights/blogs/keeping-current-disclosure-and-governance-developments/20221214-sec-updates-non-gaap-compliance-and-disclosure-interpretations) and the [CAQ](https://www.thecaq.org/wp-content/uploads/2023/01/caq_alert-2023-01-sec-nongaap-cdis-updates_2023-01.pdf). The cases differ by document:

- **Rockwell:** staff said excluding corporate costs from total segment earnings appears to remove normal recurring costs. Rockwell conceded and will recast ([letter](https://www.sec.gov/Archives/edgar/data/1024478/000000000026002741/filename1.pdf)).
- **Topgolf Callaway:** staff challenged adding back $12.7M for abandoning the Shankstars game, since exiting products looks normal. Topgolf defended it as its first and only mobile game. The file closed on [1 Jul 2024](https://www.sec.gov/Archives/edgar/data/837465/000000000024007422/filename1.pdf), and my query found no second comment letter.

The same question got opposite outcomes, and the reason sits in company-specific facts. That is why the system needs retrieval over the company's own filings as well as a rule list.

### GROUND TRUTH: strong, with a trap

Letters give real, dated, located answers. Replies add what happened next: [Insperity](https://www.sec.gov/Archives/edgar/data/1000753/000000000024011113/filename1.pdf) received comments, and its [reply](https://www.sec.gov/Archives/edgar/data/1000753/000100075324000078/filename1.htm) says it will change disclosures and includes redlines.

Three limits matter:

1. **No comment does not mean clean.** Staff do not catch everything, so only positives are trustworthy.
2. **Closing letters do not tell you who won.** All six I read use the same "We have completed our review" wording whether the company conceded or defended. Labels must come from reading replies and the next filing.
3. **Sample selection.** Staff choose whom to review.

**Fix for limit 1:** use each company as its own control. The filing before the letter is the positive, and the corrected filing after it is the matched negative. Insperity's redlines give exactly this pair.

### EXACT PART: strong

- **Arithmetic:** does the reconciliation foot, and does the start point tie to GAAP?
- **Position:** does the GAAP measure come first in headlines and tables?
- **Recurrence from XBRL:** Diebold's tagged `RestructuringCharges` were $50.2M (2019), $81.6M, $28.2M, $124.2M, $38.9M + $22.6M (two 2023 periods), $106.1M and $94.3M (2025). It was charged in every year, and staff asked about Diebold's restructuring adjustments.
- **Year-over-year wording:** Topgolf's release lists IT integration and implementation costs under "non-recurring items" for both 2023 and 2022. Staff's comment was about something else, so this shows a check that could run, not a catch staff confirmed.

**Caution:** Item 10(e)(1)(ii)(B) is about the *description*, not the adjustment. Question 102.03 says a company may still adjust for a charge it cannot call non-recurring. A tool that treats recurrence as "not allowed" is simply wrong. Getting this distinction right is a good test of domain care.

### Fit with Tresata's questions

| Question | Answer |
|---|---|
| Exact vs probabilistic | Code does arithmetic, ordering and recurrence. The LLM only judges "normal for this business" and must return a verdict plus quoted evidence |
| Where knowledge lives | Regulation text and C&DIs in a dated store, one record per answer with its own date (answers carry stamps such as [May 17, 2016]). Past staff letters in a retrieval index as precedent, never as rules. Company facts retrieved live from its own filings |
| Staleness | Three kinds: rule text changes (Dec 2022); practice shifts with no text change (the total-segment comments in 8 of 45 letters; a search summary linked the 2025 rise in segment comments to ASU 2023-07 and credited Ideagen/Audit Analytics, but I could not find that on the pages I checked, so verify it before citing); staff priorities change. Each precedent should carry a date and be down-weighted or revalidated when a rule date passes it |
| Traceability | Every flag cites the adjustment line, the C&DI question and date, the source filing passage and any precedent letter |
| Human review | The output is a reviewer's queue, never a pass. It should say "not flagged", never "compliant" |
| Weakest point | Positive-only labels, and letters that show what staff questioned, not what was wrong |

### Commercial overlap

All vendor claims, untested:

- [Intelligize+ AI](https://www.intelligize.com/solution/strategy/accounting-solutions/): research across filings and letters
- [Finrep](https://drv27klj307lv.cloudfront.net/finrep-one-pager.pdf): comment-letter explorer and scrutiny alerts, the closest match
- [Nasdaq Lens](https://www.nasdaq.com/solutions/nasdaq-lens/finance): focus-area reports
- [Greenshoe](https://www.accessnewswire.com/newsroom/en/computers-technology-and-internet/greenshoe-lands-3m-to-launch-the-first-ai-native-platform-for-pub-1100709)

One search found none claiming adjustment-by-adjustment review against dated C&DIs with a deterministic layer. That is not proof no such tool exists. Workiva was not checked.

### EXCLUDED risk: low, but say so up front

This applies a stable rule to a public document. It does not map incoming circulars to internal policy. A reader may still see a resemblance to the assignment's first example, so the brief should draw the distinction explicitly.

### Prototype suggestion

Take 10-15 pre-letter and post-fix filing pairs. The pre-letter filings must cover normal-recurring cases that were both conceded and defended. Run only on text available before the letter date. Report misses, and treat flags beyond the staff's comments as "unverified", not false positives.

---

## 4. Survivor 2: Single audit finding reviewer

### Problem

Entities spending above the threshold ($1M for fiscal years beginning on or after 1 Oct 2024, per [AAFCPA](https://www.aafcpa.com/?p=27089) and [GAO](https://gao.gov/assets/d25107291high.pdf)) get a single audit. For each finding, the responsible federal agency or pass-through entity must issue a written management decision within six months of FAC acceptance, stating whether it is sustained and what happens next ([2 CFR 200.521](https://www.ecfr.gov/current/title-2/subtitle-A/chapter-II/part-200/subpart-F/subject-group-ECFR4424206eaecf751/section-200.521)).

The reviewer must decide two things from free text: is this really a new problem, and does the corrective plan fix the stated cause?

### REAL: pass on government evidence, weak on forums

- [GAO-17-159](https://www.gao.gov/products/GAO-17-159): over 30,000 reports for FY2015. Most selected subagencies lacked well-designed procedures for timely management decisions. Only two, both in Education, had risk-based approaches to high-risk and recurring findings.
- [GAO-23-106160](https://gao.gov/assets/d23106160HIGH.pdf): HHS missed the window on 7 of 11 decisions and Interior on 7 of 12. Both cited staffing gaps.
- [GAO-25-107291](https://gao.gov/assets/d25107291high.pdf): 162 TANF findings across 37 states. 37 repeated for two or more years, and three were unresolved for over a decade.
- **Forums:** no direct single-audit practitioner thread found. The nearest is an [r/InternalAudit thread](https://www.reddit.com/r/InternalAudit/comments/1sxwwbz/) on frustrations, where one commenter wrote "Close it on paper, same issue next cycle." That is internal audit, not single audit, and other commenters suspected the original post was AI-written.

### PUBLIC DATA: pass, fetched

Source: `api.fac.gov`, using the public `DEMO_KEY` with no sign-up.

| Table | 2022 rows | 2023 rows | 2024 rows |
|---|---:|---:|---:|
| `findings` (structured) | 20,000 (cap) | 20,000 (cap) | 20,000 (cap) |
| `findings_text` | 17,888 | 20,000 (cap) | 17,779 |
| `corrective_action_plans` | 17,000 | 18,079 | 16,284 |

**This is a slice, not the full data.** The 20k page cap truncated tables, and the `findings` rows cover only 1,720-3,096 reports per year, because one finding spans several award rows. Larger filers are probably over-represented. Going further needs a free api.data.gov key, which is a sign-up you would do yourself.

Fields include `is_repeat_finding`, `prior_finding_ref_numbers`, `type_requirement`, `is_material_weakness`, `is_questioned_costs` and `fac_accepted_date`.

Example: City of Scott, report `2023-06-GSAFAC-0000009709`, finding 2023-003. It has criteria, condition, cause, effect and a plan to "review financial policies and procedures". The auditor found a report that did not reconcile by $193,118, and the fix names no concrete step.

### Experiment 1: is the auditor's repeat flag reliable?

14,066 unique findings, of which 4,564 (32%) were flagged repeat at any award row. 117 had mixed flags across rows, and my first run mishandled those, so I re-ran it. For 5,288 findings with prior-year text from the same auditee, I took the best TF-IDF match against that prior year.

| Flag | n | Median similarity | ≥0.5 | ≥0.7 | ≥0.85 |
|---|---:|---:|---:|---:|---:|
| Repeat | 2,600 | 0.82 | 85.2% | 68.2% | 43.4% |
| Not repeat | 2,688 | 0.15 | 11.1% | 5.2% | 2.3% |

The flag mostly holds up. I then read 30 random cases from the 299 "not repeat" findings at ≥0.5:

| My reading | Count |
|---|---:|
| Same problem, same program | 16 |
| Same control weakness, different program or state unit | 6 |
| Same program, different error | 2 |
| Unclear | 2 |
| Not the same | 4 |

So 16 of 30 is about 53%, with a rough 95% interval of 36-70%. Applied to the 11.1%, that implies about 4-8% of "new" findings with prior-year text are repeats. Another 2% or so are control-level recurrence across programs, which the form has no field for.

**Caveats:**

- Labels are mine, made from truncated snippets.
- I did not verify the form's definition of "repeat". An auditor may properly treat a problem as new if the earlier one was fixed.
- Cases below 0.5 similarity were not reviewed.

**Hard contradictions are rare.** A regex found 22 of 10,673 "not repeat" findings citing a prior reference number in their own text. For example, `2024-06-GSAFAC-0000363722` / `2024-005` says "similar to prior year finding 2023-004". The narrow regex undercounts: case 19 in my sample says "Prior-year finding: Yes" and was missed. The row cap could also create a few false contradictions.

### Experiment 2: does plan text predict recurrence?

The outcome label is public and needs no invented examples: a 2023 finding is "back" if a 2024 finding cites it as a prior reference. The model used 1,284 findings (554 back) from 682 auditees, with 5-fold CV grouped by auditee.

| Features | AUC |
|---|---:|
| Structured only (already a repeat, severity, type) | 0.655 |
| Plan text, TF-IDF | 0.688 |
| Finding text, TF-IDF | 0.709 |
| Plan text + structured | 0.713 |

Cheap signals were weak too. Plans naming an owner came back 44.9% of the time against 53.4% without. Where management disagreed, 64.5% came back (n=31).

**Honest reading:** bag-of-words plan text adds only about 0.06 AUC. An LLM was not tested. It may do better, or the plan may simply not contain the signal. Rows also include only auditees with findings in the 2024 slice, so recurrence rates are inflated and not population rates.

### AI NEEDED: pass, narrowly

**Strongest argument against AI:** the flag exists, its reference chain is consistent (0 mismatches between flag and prior reference in all three years), and a sorted spreadsheet covers most triage.

**Does it beat the idea? It beats the simple version.** A pure "find repeats" tool loses. What survives is the part code cannot do: spotting the same weakness across programs, and judging plan against cause. The narrow pass depends on that second judgement, and Experiment 2 does not yet prove it works.

### GROUND TRUTH: partial

Structured fields and the next-year outcome are real. **Actual management decisions were not found publicly at scale**, so the system's real output has no published answer to score against. I found templates, not a decision corpus.

### EXACT PART: strong

Deadlines from `fac_accepted_date`, prior-reference chains, questioned-cost totals, severity counts, and required plan elements (owner, action and date, per a [DOL OIG review](https://www.oig.dol.gov/public/reports/oa/2016/24-16-003-03-360.pdf) as summarised in search results).

### Fit with Tresata's questions

- **Knowledge lives in:** 2 CFR 200 (revised in 2024) and the annual OMB Compliance Supplement, each pinned to the audit year.
- **Staleness:** [per an August update from Schneider Downs](https://schneiderdowns.com/our-thoughts-on/august-update-on-the-2026-compliance-supplement-key-reminders-for-organizations/), the 2026 Supplement had not been issued. A finding must be judged by the rules for its own year, not the latest.
- **Weakest point:** no published decisions, and the audience fit, since this is government grants rather than banks. I did not reach the Supplement PDF: my guessed URL returned 404, and the search results' Part 1 PDFs were not fetched.
- **Commercial:** I found generic audit-management tools ([Kissflow](https://kissflow.com/solutions/education/single-audits-and-sponsor-reviews/), vendor claim). I found nothing addressing the management-decision step.

---

## 5. Survivor 3: Principal-vs-agent judgement check

### Problem

A company must decide whether it controls a good or service before transfer. That decides whether revenue is reported gross or net. It changes the revenue line, sometimes hugely, without changing profit.

### REAL: pass

Revenue stays a top comment area. Search counts since 2021-22: 176 hits for "principal", "agent" and "ASC 606", and 247 for "principal", "agent" and "gross". Of the 57 comments in my 45-letter sample that were not about non-GAAP, 21 touched revenue by first-match regex.

### PUBLIC DATA: pass, thin

31 CORRESP hits cite ASC 606-10-55-37 since 2021. Fetched:

- [Marqeta's reply](https://www.sec.gov/Archives/edgar/data/1522540/000162828025017648/filename1.htm), with [closure on 22 Apr 2025](https://www.sec.gov/Archives/edgar/data/1522540/000000000025004225/filename1.pdf)
- [Insperity's letter](https://www.sec.gov/Archives/edgar/data/1000753/000000000024011113/filename1.pdf), comment 4, and the start of its reply. I did not read Insperity's answer to comment 4.

Marqeta says the governing contract was filed as an exhibit to an 8-K/A. I did not fetch that exhibit.

**The real discovery:** CORRESP replies are public technical accounting memos. That kind of reasoning is normally private.

### AI NEEDED: pass (strong)

**Strongest argument against AI:** the indicators in ASC 606-10-55-39 are a fixed checklist. **It does not beat the idea**, because the checklist is fixed but its answers are buried in each contract. Marqeta shows this: under one renewal it stays principal for transaction processing but moved related revenue to net after Block took over the card network relationship.

### GROUND TRUTH: good, but small

The label is the company's position plus whether staff closed without a forced change, and closures alone do not show agreement. Roughly 30 deep cases is enough for a demo, not for robust evaluation. Answers also leak: the filing being tested usually states the conclusion, so inputs must be restricted to contract and business facts.

### EXACT PART: weak

Only the gross-to-net arithmetic is exact. That is the main reason it ranks third for a brief judged on the exact vs probabilistic split.

### Commercial

Not checked. From memory, contract-to-ASC 606 tools exist. Verify before claiming a gap.

---

## 6. What I did not do or could not reach

- No LLM was run on any candidate. Every "AI could do this" is untested.
- Hand labels (30 FAC cases, the outcome readings) were by me only, from snippets.
- Only about 5 of the 12 traced non-GAAP replies were read for the specific outcome. I have no concession rate.
- Comment-type counts are first-match regex on a relevance-ordered pool.
- Whether C&DIs changed after Dec 2022: the page says not, but the page came through a reader and may be cached.
- Not reached: pcaobus.org (bot check), Compliance Supplement PDF, SEC financial statement datasets (403 by plain curl; jina not tried).
- Not tested: ESMA or FRC enforcement data, restatement-severity judgement, and "appears inconsistent" staff comments (283 hits), which could extend Survivor 1.
- **A correction worth repeating:** a search summary attributed the TANF single audit report to GAO-25-107226. That page is about TANF data. The right one is GAO-25-107291. Check citations from summaries before they go in the brief.
