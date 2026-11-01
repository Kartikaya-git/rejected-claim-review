# Investments, capital markets and insurance: problem search

Research date: 31 October 2026. Scope: fund operations, private markets, securities offerings, research, ESG, ratings, underwriting, claims, policy wordings, reinsurance, plus leveraged-loan covenants, which I added because it scored well.

**How to read the evidence labels**
- **Measured**: I fetched the data and computed the number myself. Scripts and raw files are in the session scratchpad and are not part of this project.
- **Read**: I opened the source and read it.
- **Secondary**: from a search summary or trade press. I did not open the primary document.
- **Desk judgement**: reasoned, not tested. Any kill marked this way could be overturned by real testing.

---

## Bottom line

| Rank | Candidate | Excluded? | Real | Public data | AI needed | Ground truth | Exact part |
|---|---|---|---|---|---|---|---|
| 1 | Would this declined travel claim survive the ombudsman? (UK FOS) | Clear | Pass (regulator and consumer body; no insurer-side testimony) | Pass, 91,118 insurance decisions, 671 indexed and 591 parsed | Pass, with a warning | Pass, but the label is coarse | Pass |
| 2 | Catch what SEC staff would catch before an IPO draft is filed | Clear | Pass, moderate (academic and law-firm; dated numbers) | Pass, full draft → letter → fix chain traced | Pass | Pass, the richest of the three | Pass |
| 3 | What covenant terms are in force this quarter after N amendments? | Clear | **Weak** (academic only; no practitioner pain found) | Pass, traced end to end for one issuer | Pass for definitions, **weak** for ratio levels | Pass, company states ratio and limit | Pass, the cleanest of the three |

Recommendation: candidate 1 for the strongest gate record and staleness story. Candidate 3 is the best pure architecture story, but its REAL gate is the weakest. Fix that first if you prefer it.

---

## 1. Process map

| Process | Main steps | Human steps today | AI could do or assist |
|---|---|---|---|
| Fund operations | Trade capture, pricing, NAV, reconciliation, reporting | Break investigation, pricing exceptions, sign-off | Explaining breaks. Most of the process is data, not documents |
| Mandate compliance | Read IMA or prospectus, code rules, pre/post-trade test, resolve breaches | Reading mandates, coding rules, judging ambiguous limits | Translating free-text limits into coded rules |
| Private markets LP/GP | Fund terms, capital calls, fee and waterfall calculation, quarterly reports | Reading LPAs, calculating offsets, LP reconciling reports by hand | Extracting terms, checking fees against the LPA |
| Securities offerings | Due diligence, draft S-1 or F-1, staff review, respond, price | Drafting, cross-checking numbers, answering staff comments | Pre-screening drafts, consistency checks, drafting responses |
| Sell-side and buy-side research | Read filings and calls, model, write note | Reading, modelling, forming a view | Summaries, guidance tracking |
| ESG disclosure | Collect metrics, draft report, assurance, rate | Data collection, narrative drafting, claim checking | Claim extraction, framework mapping |
| Credit rating analysis | Collect data, analyse, committee, publish rationale, surveil | Analysis, committee judgement, monitoring triggers | Trigger extraction, surveillance alerts |
| Leveraged loan monitoring (added) | Read credit agreement, track amendments, calculate covenant, watch headroom | Maintaining conformed terms, reading add-back clauses | Reconstructing terms in force, classifying add-backs |
| Insurance underwriting | Submission intake, risk assessment, pricing, bind | Reading broker submissions, judging risk | Submission triage |
| Claims handling | Notification, coverage check, investigate, decide, pay or decline, complaint, final response | Coverage decision, clause interpretation, complaint review | Clause applicability, comparable outcomes |
| Policy wording comparison | Collect wordings, compare, advise, renew | Reading and redlining | Semantic difference detection |
| Reinsurance treaties | Slip, wording, cessions, bordereaux, claims recoveries | Wording review, tracking addenda, checking recoveries | Terms-in-force reconstruction |

---

## 2. Kill list

| Candidate (who, what task) | Gate failed | Reason | Evidence level |
|---|---|---|---|
| Fund holdings vs prospectus limits (compliance analyst) | REAL, unresolved | N-PORT is now reachable through the reader: I read the NPORT-EX for BlackRock LifePath ESG Index 2030 Fund. The data gate is therefore no longer the blocker. I found no new pain evidence and did not pursue it further | Read (data); pain untested |
| Numeric mandate limit monitoring (compliance analyst) | AI NEEDED | Once a limit is coded it is a rule. Portfolio compliance systems exist for this | Desk judgement |
| Fund expense or fee table checks | AI NEEDED | Structured tagged data, one rule for everyone | Desk judgement |
| LPA fee and offset recalculation (LP analyst) | PUBLIC DATA | Pain is real: SEC exam alerts and an August 2025 enforcement action concern offsets inconsistent with LPAs (Secondary). LPAs are confidential, and I found no public corpus | Secondary; no corpus found |
| BDC advisory fee recalculation as an LPA proxy | REAL | Agreements and fees are public, but I found no evidence that anyone suffers here. Not data-tested | Desk judgement |
| GP quarterly report extraction (LP analyst) | PUBLIC DATA | Reports are private. Vendors already serve this | Desk judgement |
| BDC cross-mark comparison of the same loan | AI NEEDED | Rate, spread and maturity may give a near-exact match key, so code probably wins. Not tested | Desk judgement |
| Earnings call or filing summarisation (analyst) | Fresh angle | Passes data but is well trodden, and has no ground truth or exact part | Desk judgement |
| Risk factor change detection (analyst) | Fresh angle | Well trodden in academic work. Diffing does most of the work | Desk judgement |
| Sustainability report claim extraction | Fresh angle, GROUND TRUTH | Well trodden, with no published answers to score against | Desk judgement |
| Sustainability-linked bond trigger tracking | REAL | Interesting doc-specific terms. I found no pain evidence and did not test data | Desk judgement |
| Commercial underwriting submission triage | PUBLIC DATA | Submissions are private client data | Desk judgement |
| Life or medical underwriting | PUBLIC DATA | Personal data | Desk judgement |
| Filed US policy form comparison | PUBLIC DATA | SERFF returned 403 to plain curl. The reader reached only a landing page that leads to a user agreement. I did not accept it. No filing reached | Read |
| Indian ombudsman award analysis | PUBLIC DATA | Would be a better fit for you than the UK. `cioins.co.in/Awards` and `/Archives` returned pages, with one `Recommendation.pdf` link and no award PDFs. Volume figures exist (31,490 health complaints in FY2023-24, Secondary), but I reached no award corpus | Read |
| Reinsurance treaty terms in force | REAL | Disputes do happen (a 2026 English ruling turned on one word, Secondary). Data exists: 243 EDGAR search hits, and I read Trupanion's Addendum #11, which says the agreement "has been amended ten times previously". I found no survey or practitioner pain. Same architecture as candidate 3, with less ground truth | Read (data); Secondary (pain) |
| California health plan denial review (DMHC) | Parked, not killed | Passes most gates. CSV reached: fields include Determination (`Upheld`/`Overturned Decision of Health Plan`) and Findings free text. Weak exact part, no policy wording in the data, and a crowded commercial space (Desk judgement). Closest alternative to candidate 1 if UK copyright worries you | Read |
| Rating trigger early warning (bond analyst) | Parked, not killed | See section 6 | Measured, small sample |

---

## 3. Survivor 1: declined travel claim vs the ombudsman

### Problem
A UK insurer's complaint handler reviews a declined travel claim before sending the final response. The decision depends on whether the clause relied on truly applies to these facts, and whether the ombudsman would see it as fair. Today that means reading the policy wording in force and remembering how similar cases went. A rejected complaint that reaches the Financial Ombudsman Service costs a £650 case fee after the free allowance (Read, FOS Plans and Budget 2025/26), and an overturn means paying the claim and often distress compensation as well.

Keep it narrow: one product line, one question. "Does the cited clause support this decline, and what do comparable decisions show?"

### Why it passes each gate

**Excluded.** Clear. This is not mapping circulars to policies. It compares a clause and facts against adjudicated outcomes.

**Real.**
- Which? (June 2024, Read): FOS publishes decisions "as PDFs without structured data", so reasons for upholding are not easy to analyse. Which? asks for reason metadata. In its 2023 sample, 2,080 of 4,087 complaints were upheld.
- Travel insurance complaints upheld: 44% in 2023-24, up from 36% (Which? figure, Secondary). A five-year average of 39%, the highest major general insurance line (Insurance DataLab via Insurance Times, Secondary; the source is a data vendor).
- 85% of travel complaints relate to the claims experience (Insurance DataLab, Secondary).
- FCA thematic review TR14/8 called for better claims management and terms (Secondary, and old).
- **Gap:** no insurer complaint handler says this hurts them. r/InsuranceProfessional top-of-year (100 posts) had nothing on it. Forum evidence is consumer-side only. Insurer pain is inferred from fees and regulatory attention.

**Public data.** Reached. The FOS decision database reports 91,118 insurance decisions (excluding PPI), and a travel keyword search returned 26,679 results. I indexed 671 travel decisions from alternate months of 2023-25 (334 upheld, 337 not, balanced by construction). Of those, 591 parsed cleanly. Decisions are anonymised ("Mr and Mrs P"), though they do name the insurer.

Sample actually read: DRN2518804 (LV, travel). The exclusion was for back pain, and the fall caused leg pain. It quotes the policy text: "You won't be covered for any claim that is in any way related to a pre-existing medical condition…"

In the parsed decisions, about 89% discuss policy terms and about 69% contain a quoted passage of at least 40 characters (Measured, by regex).

**Copyright warning.** The FOS site says it owns the copyright and permits extracts "for personal use", with no modification or misleading use (Read). Robots.txt does not block decisions. A student prototype using a small sample with citations looks low risk, but I am not a lawyer, and you should not republish the corpus.

**AI needed.** Passes, with a warning.
- A keyword rule cannot decide it. Among decisions mentioning pre-existing conditions, 57% were upheld, about the same as the sample's base rate of 50% (Measured).
- FOS decides on fairness, and individual decisions are "decided on their own facts" (Read), so no single rule exists.
- **Strongest argument against AI:** a plain TF-IDF logistic regression with no LLM predicted the outcome from the facts section. Results below. This does not beat the idea, but it changes the design.

| Baseline (no LLM) | AUC | Notes |
|---|---|---|
| Facts with investigator sentences | 0.89 | n=453. Leaks the outcome |
| Outcome words removed | 0.83 | Still leaks: "recommended", "compensation" |
| Stricter removal, insurer names removed | 0.75 | n=413, 5-fold |
| Same, trained before Jul 2024, tested after | 0.70 | n=242 train, 171 test. **Lower across time** |

Top features include insurer shorthand and generic words, not clause reasoning. Leakage probably remains, since the ombudsman wrote the facts after deciding. So these numbers overstate real predictive power. The conclusion: do not build an outcome predictor. A probability that cannot cite a clause is useless to a handler. Build a clause-level reviewer that cites its sources.

**Blind sanity check.** I judged 12 random cases (6 upheld, 6 not) myself from the stripped facts, with no policy wording: 8 of 12 correct. This is one reader on a small sample, not a system. One miss matters: in DRN-4902958, the ombudsman agreed the main decline was fair, yet the case is labelled upheld, apparently on a side issue (I read only the opening findings).

**Ground truth.** Pass, with care. Every decision is labelled upheld or not upheld. That label sits at complaint level, not clause level, so the first task for any evaluation is to extract issue-level findings from the decision text.

**Exact part.** Natural. Policy purchase date vs trip start, cover dates, look-back periods, waiting periods, excess, and benefit tables. Example from DRN-5187114: "£100 for the first completed 8 hours delayed then £100 per hour thereafter, up to £500".

### Architecture sketch

| Component | Exact or probabilistic | Where knowledge lives |
|---|---|---|
| Wording version lookup by insurer, product, inception date | Exact | Versioned document store |
| Dates, look-back, excess, benefit calculation | Exact | Code |
| Does this clause apply to these facts | Probabilistic | Model, grounded on retrieved clause text |
| Comparable decisions, for and against | Probabilistic retrieval | Index stamped with decision date and regime |
| Final decision | Human | Complaint handler |

Each statement must carry a clause reference or decision reference (DRN).

### Staleness: the strongest part of this idea
- **Measured:** the upheld share of published insurance decisions moved sharply.

| Year | Upheld | Not upheld | Upheld share |
|---|---|---|---|
| 2019 | 2,043 | 3,796 | 35% |
| 2021 | 2,732 | 5,088 | 35% |
| 2023 | 3,641 | 4,111 | 47% |
| 2024 | 3,538 | 3,935 | 47% |
| 2025 | 3,138 | 4,903 | 39% |
| 2026 to date | 1,941 | 4,204 | 32% |

I cannot say why it moved. Case mix may explain much of it, and this covers final decisions only, not all complaints.

- **Read:** on 17 March 2026 the Treasury set out plans to legislate so that firms complying with relevant FCA rules are treated as having acted fairly and reasonably, with FOS seeking the FCA's view on ambiguous cases (MortgageSoup report; I did not read the Treasury paper). If enacted, old decisions become weaker precedent on a known date.
- Design consequence: tag every decision by regime, downweight or flag those before a cut-off, and treat the legislation's commencement as an index invalidation event. Policy wordings need effective dating so a 2023 claim never reads a 2025 wording.

### Weakest points
1. **Input mismatch:** real inputs are claim files and complaint letters, which are private. Public facts are the ombudsman's cleaned summary, written after deciding. Real-world performance will be worse than any test here.
2. Survivorship: only disputes that reached final decision are visible. Most complaints settle earlier.
3. Full policy wordings at the claim date are not in the decision, only quoted fragments. I did not test retrieving wordings from insurer sites.
4. UK rather than Indian. The Indian equivalent failed the data gate.
5. **Commercial:** I did not survey vendors for this one. Claims AI is a busy market generally, so check before claiming freshness.

---

## 4. Survivor 2: catch what SEC staff would catch before filing

### Problem
An IPO deal team (issuer counsel, finance staff) submits a draft registration statement. SEC staff respond with numbered comments, and each round costs time. The tool screens a draft before submission for two things: internal inconsistencies, and claims staff would likely challenge.

### Gates

**Excluded.** Clear. This is not circular mapping: it predicts reviewer comments on a document.

**Real.** Moderate.
- Staff review typically 90 to 150 days (Orrick, Secondary).
- First-round comments fell from 39 to 27 between 2013 and 2015 (Audit Analytics, Secondary, dated).
- Li and Liu (Review of Accounting Studies, 2017): issuers cut offer price after comment letters (Secondary via abstract).
- Forum evidence: none found.

**Public data.** Reached, end to end. This is the best result of the research.

Measured on 15 first-round letters (2024, non-SPAC; first search hits, not a random sample): **199 comments, median 14 per letter**, range 6 to 22. 7.5% had a close match in another letter's first 220 characters, so 92% look document-specific.

For 11 of 11 letters checked, a draft was indexed in EDGAR, and where the letter named a submission date it matched the draft date (the script hit a rate limit before the other 4).

**Full trace for one company (Kandal M Venture, Form F-1):**
1. Draft filed 28 Jun 2024: capitalization table shows 3,182,940, balance sheet shows 7,184,114. Both numbers confirmed in the filing text.
2. Letter 25 Jul 2024, comment 5: quotes both numbers and asks why not all long-term obligations are included.
3. Amended draft 5 Aug 2024: 3,182,940 is gone. The fix is visible.

Same letter, comment 6: website plan vs a website address already disclosed on another page. A consistency catch that requires judgement.

**AI needed.** Pass. Comments like "you characterize your platform as 'leading' and 'world-class'. Please provide the basis" and "best-in-class... imply an expectation of regulatory approval" need judgement about the specific document. Strongest counter: a boilerplate checklist handles the repeated items, like Rule 163B written communications (6% of comments). That is true for the 7.5%, and does not reach the rest.

**Ground truth.** Excellent. Three layers: the letter (what staff asked), the amended draft (what changed), and correspondence (how the issuer argued), though CORRESP returned 0 hits for Kandal, so this layer is not universal.

**Exact part.** Numbers across sections (the Kandal case), age of financial statements, and Item 402 fiscal-year updates. About 5% of comments use explicit mismatch language (regex, overlapping categories).

### Weakest points
1. Absence of a comment does not mean a draft is clean, so precision is hard to measure. Recall is measurable.
2. **Recent data looks thin, and I cannot explain why.** Search hits for first-round letters: 286 in H2 2024, 126 in H2 2025, 12 in Jan-Apr 2026, 2 in May-Oct 2026 (each letter appears twice, as PDF and text). Letters are released with a lag, and shutdown backlogs were reported (Secondary). Deloitte reports letters falling 10% in review year 2025 (Secondary). The 2026 drop is too large for that alone, but it may be release timing. Do not claim the SEC stopped commenting.
3. Staff priorities drift, which is both the staleness risk and a good design discussion.
4. My sample leans towards small foreign filers, so comment patterns may not carry over to large US IPOs.
5. **Commercial:** Intelligize and others offer comment letter search, and finrep.ai markets in this space (Secondary). Freshness comes from the draft-to-letter-to-fix evaluation, not the idea itself.

### Staleness
Staff focus shifts by topic. Measure by training on older letters and testing on newer ones. Chairman Atkins directed a Regulation S-K review in January 2026 (Secondary), so rule references could change.

---

## 5. Survivor 3: covenant terms in force after N amendments

### Problem
A bond or loan analyst needs the current financial covenant for a borrower: the limit this quarter, how EBITDA is defined, and what headroom remains. The answer is split across a credit agreement of over 600,000 characters and later amendments. Each amendment supersedes part of the earlier text.

### Gates

**Excluded.** Clear. Note it overlaps lending, so check it does not duplicate another research stream.

**Real.** Weak.
- Contract EBITDA definitions vary widely across syndicated loans, by add-back count (University of Houston / Fed-linked working papers, Secondary).
- 59% of sponsored leveraged loans had no cap on such add-backs as of 4Q17 (LSTA citing Xtract, Secondary; vendor-sourced and old).
- **No measured rate of analyst error found, and nothing from practitioners.** r/private_equity and r/CorporateFinance listings had no relevant posts; r/LevFin returned nothing.

**Public data.** Reached. Rayonier Advanced Materials, traced across filings (all Read):
1. Term Loan Credit Agreement, 20 Jul 2023, about 610,000 characters. `EBITDA` has numbered add-backs. Clause (6), business optimisation and restructuring costs, carries a cap.
2. Amendment No.1, 2 Jan 2024: limit 5.25x for Q4 2023 to Q2 2024, then 5.00x, 4.75x, then 4.50x. Exhibit lines confirm the 8-K text.
3. 10-Q for Q1 2024: the amendment raised limits above the original 4.50x, with a 0.25% fee on the principal if the ratio exceeds 4.50x in those quarters.
4. Press release: "consolidated secured net leverage ratio was 4.4 times covenant EBITDA".
5. October 2024: refinancing replaces the whole thing. The 2029 Term Loan sets 5.00x, 4.75x, 4.50x.

**Why this is a sharp example:** at Q1 2024 the true headroom is 0.85x (5.25 vs 4.4). A stale reading of the original agreement gives 0.10x (4.50 vs 4.4). And a fee trigger sits between the two limits, so the old number still matters. Then a refinancing makes all of it obsolete.

**AI needed.** Mixed.
- Strongest counter: for limits, the 10-Q often just says the answer. Code plus one lookup wins whenever a company discloses clearly. That argument partly beats the limits version of the idea.
- It does not beat the definitions version: which add-backs apply, what is capped, and how amendments change the wording differ agreement by agreement. Ground truth is thinner there, because a reported covenant reconciliation shows a total, not why each line is allowed.

**Ground truth.** Good for limits and reported ratios. Only 10 hits for the exact phrase "Covenant EBITDA" in 10-Ks from 2025 onward, so wider coverage needs other phrasing. 52 hits for 10-Qs mentioning a maximum total net leverage ratio with an amendment.

**Exact part.** The cleanest of the three: period-to-limit lookup, headroom arithmetic, add-back cap arithmetic.

### Staleness
This is literally the problem. Knowledge has an effective date, a superseding document and a termination event. The architecture is an event log of amendments, with each clause carrying valid-from and valid-to dates, not a flat retrieval index. Flat retrieval would happily return the 4.50x.

### Weakest points
1. Weak pain evidence.
2. Redline amendments and conformed exhibits vary in format. Rayonier is one case, and I have not tested others.
3. **Commercial:** paid covenant research and credit data vendors exist in this market (Desk judgement, not surveyed).
4. Private credit agreements, where pain is likely highest, are not public.

---

## 6. Parked: rating trigger early warning

**Idea.** Extract each rating's stated downgrade triggers, compare them against quarterly results, and alert a bond analyst before surveillance action. Rating agencies were penalised over IL&FS, and SEBI tightened disclosure after the 2018 collapse (Secondary).

**Why it did not make the top 3:**
- **Legal risk, found by reading the fine print:** CRISIL rationales say extractions by any person "including by use of any generative artificial intelligence" are unauthorised, breach its IP rights, and invite legal action. Your rule is no legal risks, so CRISIL is out. Also, its pages needed the reader's browser mode; direct connections were refused.
- ICRA PDFs read through the reader. Of 36 random IDs, 14 returned content (the rest failed, and the errors I inspected were rate limits), 9 had downgrade language, and only 4 had a number in it by regex. Example without one: "weakening of debt protection metrics on a sustained basis". So most triggers cannot be tested exactly. I did not check ICRA's reuse terms properly.
- Not tested: whether trigger breach actually precedes rating action.

Worth reopening only if you want an India-focused credit idea and can confirm ICRA's terms.

---

## 7. What I did not check

- Primary SEC risk alerts and the Aug 2025 order (law-firm summaries only).
- The Treasury's own FOS review paper.
- Vendor landscape for claims and covenant tools in any depth.
- Whether full policy wordings can be matched to specific FOS decisions.
- Exa search was not tried. Reader rate limits (HTTP 429) cost several samples, and all sample sizes above are after those losses.
- Reddit search is blocked, so forum findings are from top-of-year listings only. Absence there is weak evidence.

---

## Sources

**Survivor 1**
- FOS decisions search: https://www.financial-ombudsman.org.uk/businesses/resolving-complaint/ombudsman-decisions/search
- Sample decisions: https://www.financial-ombudsman.org.uk/decision/DRN2518804.pdf, https://www.financial-ombudsman.org.uk/decision/DRN-4902958.pdf, https://www.financial-ombudsman.org.uk/decision/DRN-5187114.pdf
- FOS legal terms: https://www.financial-ombudsman.org.uk/legal-policy
- FOS Plans and Budget 2025/26: https://financial-ombudsman.org.uk/files/324591/Financial-Ombudsman-Service-Plans-Budget-2025-26.pdf
- Which? June 2024: https://www.which.co.uk/policy-and-insight/article/complaint-upheld-delay-distress-and-inconvenience-caused-by-insurers-a0tIy1M7GqFs
- Treasury plans report: https://mortgagesoup.co.uk/treasury-sets-out-plans-to-rein-in-ombudsman-and-align-rulings-with-fca
- Travel upheld rates: https://www.insurancetimes.co.uk/analysis/five-years-of-ombudsman-data-exposes-insurances-biggest-complaints/1454847.article
- FCA TR14/8: https://www.fca.org.uk/publications/thematic-reviews/tr14-8-insurers-management-claims-household-retail-travel
- FOS steering group minutes: https://www.financial-ombudsman.org.uk/files/324325/2023-07-26-Insurance-Long-Term-Savings-Investments-ISG-Minutes.pdf

**Survivor 2**
- EDGAR search API: https://efts.sec.gov/LATEST/search-index
- Kandal letter: https://www.sec.gov/Archives/edgar/data/2024656/000000000024008411/filename2.txt
- Kandal draft: https://www.sec.gov/Archives/edgar/data/2024656/000121390024056950/filename1.htm
- Kandal amended draft: https://www.sec.gov/Archives/edgar/data/2024656/000121390024065061/filename1.htm
- Audit Analytics: https://blog.auditanalytics.com/common-topics-in-ipo-comment-letters/
- Li and Liu summary: https://alphaarchitect.com/2018/03/investing-in-ipos-look-at-ipos-from-firms-with-more-sec-comment-letters/
- Orrick: https://www.orrick.com/insights/2018/06/Tips for Successful SEC Staff Review of Your IPO
- Deloitte trend: https://dart.deloitte.com/USDART/home/publications/deloitte/additional-deloitte-guidance/roadmap-sec-comment-letter-considerations/chapter-1-before-details-trends-priorities/1-3-following-a-peak-in
- Decline commentary: https://natlawreview.com/article/sec-comment-letters-are-still-telling-even-volume-falls

**Survivor 3**
- Rayonier 8-K: https://www.sec.gov/Archives/edgar/data/1597672/000119312524001028/d596153d8k.htm
- Amendment exhibit: https://www.sec.gov/Archives/edgar/data/1597672/000119312524001028/d596153dex101.htm
- Base agreement: https://www.sec.gov/Archives/edgar/data/1597672/000119312523190558/d537511dex101.htm
- 10-Q Q1 2024: https://www.sec.gov/Archives/edgar/data/1597672/000159767224000014/ryam-20240330.htm
- Q1 2024 press release: https://www.sec.gov/Archives/edgar/data/1597672/000159767224000012/exhibit991ryamq12024.htm
- FY2024 10-K: https://www.sec.gov/Archives/edgar/data/1597672/000159767225000008/ryam-20241231.htm
- EBITDA add-back paper: https://www.bauer.uh.edu/yerramilli/EBITDA_Addbacks.pdf
- Fed working paper: https://fedinprint.org/item/fedlwp/94811/original
- LSTA: https://lsta.org/?p=3305

**Others**
- Private fund offsets: https://www.stblaw.com/about-us/publications/view/2025/08/22/sec-charges-private-equity-adviser-for-management-fee-offset-practices-inconsistent-with-governing-documents
- DMHC IMR data: https://data.chhs.ca.gov/dataset/independent-medical-review-imr-determinations-trend
- Trupanion addendum: https://www.sec.gov/Archives/edgar/data/1371285/000137128524000029/ex109q42023.htm
- BlackRock NPORT-EX: https://www.sec.gov/Archives/edgar/data/893818/000141036826099782/NPORT_0CBE_54396734_0726.htm
- Rating rationale example: https://www.crisil.com/mnt/winshare/Ratings/RatingList/RatingDocs/KrystalIntegratedServicesLimited_April%2030_%202026_RR_393638.html
- ICRA sample: https://www.icra.in/Rating/GetRationalReportFilePdf?id=141776
- Reinsurance ruling: https://www.insurancebusinessmag.com/uk/news/legal-insights/single-treaty-word-triggers-61-million-dispute-in-lloyds-reinsurance-ruling-573057.aspx
- IL&FS and rating penalties: https://www.theweek.in/news/biz-tech/2020/09/22/ilfs-case-sebi-raises-penalty-to-rs-1-cr-each-on-3-rating-agencies.html
- Ombudsman India volumes: https://www.basunivesh.com/top-5-health-insurance-companies-by-complaints-cio-report/
