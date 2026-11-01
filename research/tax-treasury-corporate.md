# Tax, Treasury and Corporate Finance: Problem Search for the Tresata Take-Home

Research date: 31 October 2026. Jurisdictions: India and US, marked per item.

## Bottom line

| Rank | Survivor | Jurisdiction | Verdict |
|---|---|---|---|
| 1 | **Comparable precedent check:** does an old tribunal ruling on a transfer-pricing comparable still hold for this taxpayer and this year? | India | Strongest. Passes every gate, including both bonuses. Weakest evidence is practitioner pain, which is inferred from orders and academic work, not from forums. |
| 2 | **FTS "make available" determination** before a CA signs Form 146 (old 15CB) for a foreign remittance | India | Passes, with a serious flaw: published outcomes are heavily one-sided, so a dumb baseline may score well. |
| 3 | **Covenant calculation from a borrower-specific definition** | US | Narrow pass. Real document variation, but weak evidence of pain, no real ground truth in the filings I checked, and vendors already exist. |

Recommendation: take #1. It answers all of Tresata's architecture questions naturally, and the staleness question is the core of the problem, not an add-on.

### How much to trust this report

- **Verified** means I fetched the document and read the passage.
- **Secondary** means the claim came from a search summary or news report and I did not reach the primary source.
- **Reasoned** means a kill based on argument only, with no data test.
- Hand labels are mine alone and were not checked by a second reader. Samples are small and came from keyword searches, so they show that things exist, not how often they occur.
- I found no current figures for TP case volumes, hours spent or cost per case. The brief needs "how often" and "what it costs", and those gaps remain open.
- Reddit gave no usable evidence. I pulled the top 100 posts of the year from r/Accounting, r/tax, r/CharteredAccountants, r/IndiaTax and r/fpanda, and only consumer tax and general AI posts matched my keywords. No post title mentioned TP or covenants. I read titles only, not comment threads.
- Tools: WebSearch, jina reader, EFTS and opencli (read-only) directly, as the brief specified. I installed `pypdf` in a scratch virtualenv to read PDFs. Nothing was posted anywhere.

---

## 1. Process map

| Process | Main steps | Steps done by humans today |
|---|---|---|
| Corporate income tax compliance (IN/US) | Book-tax adjustments; compute tax; audit report; file return; respond to notices | Judging positions, drafting replies to notices, reviewing computations |
| Indirect tax (GST, US sales tax) | Classify supply; apply rate; reconcile; file; handle demands | Classifying ambiguous supplies, replying to show-cause notices |
| Tax disputes and litigation | Read order; draft objection or appeal; research precedent; argue; track outcome | Issue spotting, precedent research, checking citations are still good law |
| Cross-border withholding and treaties | Characterise payment; check domestic law; check treaty; verify TRC and Form 10F; certify; remit | Characterising the service, reading the treaty, CA certification |
| Transfer pricing | Functional analysis; pick method; search comparables; apply filters; compute margins; document; defend before TPO, DRP, ITAT | Accept/reject screening of comparables, reading annual reports, objections, tracking rulings on each comparable |
| Accounts payable and receivable | Capture invoice; match; approve; pay; collect; resolve deductions | Exception handling, dispute resolution |
| Procurement and contract obligations | Source; negotiate; extract obligations; monitor; manage renewals | Reading contracts, tracking obligations |
| Treasury and debt | Forecast cash; manage debt; test covenants; hedge; report to lenders | Reading definitions, preparing compliance certificates, negotiating amendments |
| M&A due diligence | Review data room; flag issues; negotiate; integrate | Reading contracts and tax positions, writing red-flag reports |
| Valuation | Project cash flows; choose discount rate and multiples; write report; defend | Judging assumptions, picking peer sets |

---

## 2. Kill list

Each candidate stopped at the first failed gate. "Tested" means I tried the data or read documents. "Reasoned" means it was killed by argument.

| Candidate (who, task) | Gate failed | Reason | Basis |
|---|---|---|---|
| Regulator circular to internal policy mapping for tax teams | EXCLUDED | Excluded category (a) | Reasoned |
| Rules-of-origin checks for exporters | EXCLUDED | Excluded category (b) | Reasoned |
| GSTR-2B reconciliation | Already rejected | Per brief | n/a |
| Section 143(1) intimation checking | Already rejected | Per brief | n/a |
| Amendment chain reconstruction: rebuild the current credit agreement from amendments (treasury) | AI NEEDED | In the Wynn and TopBuild chains the amendment attaches a full restated agreement, so "what changed" is a text diff. Code wins. Instruction-style amendments exist, but counsel circulates conformed copies. | Tested |
| Income Tax Act 2025 section renumbering in templates and contracts | AI NEEDED | Form numbers changed (15CA to 145, 15CB to 146, Secondary). A mapping table does this once for everyone. | Reasoned |
| Tolerance band / arm's length arithmetic | AI NEEDED | 1% and 3% bands are set by notification (Secondary). Pure calculator. Reused as the exact part of survivor 1. | Tested via search |
| Section 148 reassessment limitation checks | AI NEEDED | Mostly date and sanction logic | Reasoned |
| MSME 45-day payment rule, Section 43B(h) | AI NEEDED | Date arithmetic over invoices | Reasoned |
| AP three-way match | AI NEEDED | Rule-based, and crowded | Reasoned |
| AP invoice extraction | AI NEEDED | Commodity OCR and extraction; crowded | Reasoned |
| Duplicate payments / vendor master cleanup | PUBLIC DATA | No public ledger data; synthetic data proves nothing | Reasoned |
| Rebate or price compliance against contracts | PUBLIC DATA | Needs real invoices paired with contracts | Reasoned |
| AR deduction and chargeback resolution | PUBLIC DATA | Private data only | Reasoned |
| Cash forecasting from treasury data | PUBLIC DATA | Private data, and mostly a numeric forecast | Reasoned |
| FX hedge documentation | PUBLIC DATA | Private data; standard templates | Reasoned |
| Reply drafting for GST show-cause notices | PUBLIC DATA | Notices are private and appear only as fragments quoted in court orders | Reasoned |
| R&D credit substantiation (US Section 41) | PUBLIC DATA | Project files are private; Tax Court opinions cover only outcomes. Vendors also exist (from memory, unverified). | Reasoned |
| GST advance ruling conflicts across states | PUBLIC DATA | `cbic-gst.gov.in` did not respond to curl, and `cbic.gov.in` via jina returned only the site shell. I reached no actual ruling. Likely recoverable, but "should exist" fails by the brief's rule. | Tested |
| US customs classification from CBP rulings | PUBLIC DATA | `rulings.cbp.gov` showed a CAPTCHA warning via jina. I did not try to get around it. Also close to the excluded trade theme, and crowded (from memory, unverified). | Tested |
| Contract clause extraction for procurement (CUAD-style) | Well-trodden | Benchmarks and products exist (from memory). No fresh angle found. | Reasoned |
| Merger agreement deal-point extraction (MAUD-style) | Well-trodden | Same reason | Reasoned |
| Red-flag summaries in due diligence | PUBLIC DATA | Data rooms are private | Reasoned |
| Fairness opinion / valuation assumption checks | GROUND TRUTH and REAL | No answer key, and no pain evidence found. Delaware appraisal rulings are too few to score against (from memory). | Reasoned |
| Stand-alone citation checker for tax filings | AI NEEDED, partly | See below | Tested |

### Parked: citation verification for tax filings (India)

Pain is documented. In Buckeye Trust, an ITAT Bengaluru order was recalled after citing non-existent cases, and the Bombay High Court quashed a Rs 27.91 crore assessment in KMG Wires for relying on fabricated decisions (both Secondary, and sources differ on dates).

As a stand-alone product it fails for two reasons:

- Checking whether a case exists should be code, not AI.
- Citations to paid reporters do not resolve freely. Searching Indian Kanoon for `57 ITR 232` returned orders that cite it, not the case itself. Only a handful of proven fakes exist to score against.

Keep it as a component. The Supreme Court and High Court open datasets are reachable (see survivor 1), and the Buckeye and KMG incidents make a good "why every citation must resolve to a stored source" argument in the brief.

---

## 3. Survivor 1: Comparable precedent check (India)

### Problem

**Who:** a transfer-pricing consultant or in-house tax manager preparing objections to the Dispute Resolution Panel, an appeal to the ITAT, or a benchmarking study.

**Task:** for each company in the comparable set, find how tribunals have ruled on it, for which business segment and year, on what reason, and decide whether that reasoning carries over to this taxpayer in this year.

**Background:** Indian TP disputes turn on which companies count as comparable to the taxpayer. Remove a high-margin company and the arm's length margin falls, along with the adjustment. A case typically contests several comparables, and each needs its own research. In Freescale, the ITAT dealt with six contested companies across two segments.

### The key insight, from reading the orders

A ruling on a comparable is not a fact about the company. It is a fact about **a company, in a year, against a specific tested party, on a specific reason**. Keyword search and a plain RAG index both lose that.

| What I found | Source | Why it matters |
|---|---|---|
| The DRP wrote that a past inclusion or exclusion cannot be "blindly followed ad infinitum", and that comparability is assessed yearly on that year's facts | Highradius, ITAT Hyderabad, 12 Nov 2025, AY 2020-21, para 2.5.4.3 quoted in the order. [Link](https://indiankanoon.org/doc/9080045/) | This is the Revenue's position, not my inference. Note it is the DRP's text as quoted, not a Tribunal holding. Elsewhere the same order discusses a High Court remand in a case where the bench had simply followed the assessee's own earlier year. The Tribunal did direct exclusion of Infosys in this order. |
| Revenue argued that precedents "are cited indiscriminately", because facts may differ year to year | Adobe Systems India, ITAT, 10 Aug 2016. [Link](https://indiankanoon.org/doc/186326158/) | Direct evidence of the failure mode, from the opposing side |
| The Tribunal recalled its own order because para 12 excluded Persistent Systems and para 21 called it a good comparable | Open Solutions Software Services, ITAT Delhi, MA 250 and 277/Del/2020, AY 2014-15, 18 Oct 2022. [Link](https://indiankanoon.org/doc/170300051/) | Even the Tribunal tripped on this. Para 21 also rejected precedents because no one had compared the tested parties' functions. I did not check the outcome after recall. |
| In the same order, the AR's evidence came from consolidated accounts while the TPO had used standalone figures | Same order | Same company, wrong basis. A retrieval system would miss this. |
| Persistent Systems: directed excluded for AY 2014-15 in Pune | FIS Solutions and Synechron, [FIS link](https://indiankanoon.org/search/?formInput=FIS%20Solutions%20Persistent%20Systems%20doctypes:itat), order listing only; Synechron quotes the same direction | Contrasts with the Delhi para 21 view for the same AY |
| KALS Information Systems: excluded for AY 2006-07; accepted as comparable for AY 2022-23, with the order noting acceptance for AY 2018-19 and 2021-22 in the assessee's own case | Schneider Electric IT, ITAT Bangalore, 7 Jun 2019, para 33. [Link](https://indiankanoon.org/doc/188173311/). Wipro GE Healthcare, ITAT Bangalore, 7 Sep 2026, paras 20.11 and 20.12. [Link](https://indiankanoon.org/doc/192247873/) | A verified flip, though different taxpayers and different reasons. Exactly why the reason has to be stored. |
| Carry-over is tied to facts being unchanged: "functional profile... have not changed in this year" | GXS India and Misys orders, ITAT Bangalore. [Misys search](https://indiankanoon.org/search/?formInput=Misys%20Software%20Solutions%20comparable%20doctypes:itat) | This is the staleness rule. A ruling is valid until the company's profile changes. |

**One caution:** tribunals also lean heavily on consistency. Infosys, for example, is repeatedly excluded. Flips are real but may be a minority. I cannot give a rate, because my sample came from "exclude" queries.

### Gate results

| Gate | Result | Evidence |
|---|---|---|
| EXCLUDED | Pass | Not a regulator-to-policy mapping, not rules of origin |
| REAL | Pass, with a limit | NIPFP Working Paper 266 (2019, [link](https://nipfp.org.in/media/documents/WP_266_2019.pdf), read directly) built a database of 6,731 TP appeals from ITAT. It reports repeated litigation on identical grounds and on average 6.4% of cases sent back for fresh calculation. Its data reaches only AY 2013-14. Bloomberg Tax analysis estimates India has about a third of global TP disputes (Secondary). **No practitioner forum voices found.** Pain is inferred from orders and academic work. Interviewing one TP consultant would fix this. |
| PUBLIC DATA | Pass | Fetched 54 ITAT orders (about 6.1 MB of text) through Indian Kanoon, plus official PDFs from itat.gov.in (Travelex, 12 pages; SNC Lavalin, 10 pages; both have a text layer). Comparable financials: fetched Persistent Systems' FY13 unconsolidated financials, 42 pages, from persistent.com. NIPFP shows ITAT bulk access was possible in 2019; I did not test bulk download myself. |
| AI NEEDED | Pass, but narrower than it looks | See below |
| GROUND TRUTH | Pass | Orders state per-comparable outcomes with reasons. Freescale, for example, directs exclusion of Infosys, Infinite Data Systems and eInfochips. [Link](https://indiankanoon.org/doc/126317843/) |
| EXACT PART | Pass | Quantitative filters (related-party share, turnover, export share), margin calculation, median, tolerance band (3% generally, 1% wholesale, Notification 157/2025, Secondary), and verbatim checks of cited paragraphs |

### Keyword test (real, small)

I ran a simple rule over the 54 orders: any sentence with a company name and the word "exclude". That produced 325 hits. I hand-labelled a random 30.

| Label | Count |
|---|---|
| Direct holding on that company in that order | 7 |
| Argument, ground of appeal, or quoted precedent from another case | 16 |
| Wrong entity (Infosys BPO vs Infosys; E-Zest sentence matched on Persistent) | 5 |
| Remand or table heading | 2 |

That is about 23% (7 of 30) precision on one labeller's judgement. The failures are structural: an order quotes rival arguments, lower authorities and old cases. Conditional directions also exist. NTT Data says exclude Persistent "in case the same fails to pass aggregate RPT Filer", which is neither in nor out.

### Strongest argument AI is not needed

"Once built, this is a lookup table. A tax firm's associate with Taxmann and a spreadsheet can do it, and Big 4 firms probably keep internal trackers (unverified)."

**Does it beat the idea?** Partly. At query time, most of the work should be a lookup, and that is what the design should do. AI remains necessary in two places:

1. Building the table: turning free-text orders into structured holdings, which keyword rules fail at.
2. Judging carry-over: reading this year's annual report against the reason for the old ruling.

If an evaluation shows the AI cannot beat "follow the majority of earlier orders", then only (1) justifies it. Say so in the brief.

### Commercial landscape

I found no product that links comparable-level tribunal outcomes to benchmarking. Taxsutra has a TP litigation tracker, and Prowess, Capitaline-type databases and PwC Navigate cover financial screening and documentation (all Secondary). My search cannot prove absence. Taxsutra's paid tier may offer company-level views, which I could not see.

### Architecture sketch

| Question | Answer |
|---|---|
| Exact and auditable | Filters, margins, tolerance, quote matching, AY and bench metadata. Code only. |
| Probabilistic | Extracting holdings; judging if the reason applies now. LLM, always labelled as a judgement. |
| Where knowledge lives | A holdings table, one row per comparable, segment, AY, tested-party profile, outcome, reason, bench, paragraph and source order. Not in the model. |
| When knowledge goes stale | A row is never simply "true". It carries a validity condition: the facts behind the reason. Triggers: a new annual report that changes the fact, a High Court reversal, a recall (Open Solutions), or a change of tested party. |
| Traceability | Every output resolves to order, paragraph and stored text, checked by exact string match. Unresolvable means the claim is not shown. |
| Human in the loop | The CA or advocate signs objections. The tool drafts evidence, never decides. |
| Weakest point | See failure risks below |

### Failure risks

- Unlisted comparables may have no free annual report. Their filings may sit behind paid MCA access (not tested).
- DRP directions are not public, except where quoted in orders.
- Published orders only show disputes that reached the ITAT.
- Scanned older orders may need OCR.
- Scope is sensible if limited to one segment, such as software development services, where comparables recur.

### Small proof, if built

Use a time split. Index only orders dated before a cut-off, then for later orders predict each contested comparable's outcome and reason. Compare against "majority of earlier orders" as the baseline. Report failures by type.

### Data note

Indian Kanoon's search and pages were readable through jina for this sample. I did not check its terms for bulk use, so a prototype should prefer official itat.gov.in PDFs.

---

## 4. Survivor 2: FTS "make available" determination (India)

### Problem

**Who:** a Chartered Accountant certifying Form 146 (old 15CB), or the finance team paying a foreign vendor.

**Task:** given an invoice or contract and the vendor's country, decide if the payment is fees for technical services under the treaty, particularly whether the service "makes available" technical knowledge, and then what to withhold.

### Evidence

| Item | Status |
|---|---|
| CBDT verification launched 18 Aug 2026 covering about 394 entities and 36 professionals who issued 15CBs | Secondary, reported by multiple outlets ([SCC Online](https://www.scconline.com/blog/post/2026/08/20/income-tax-department-verification-suspicious-foreign-remittances/), [CAclubindia](https://www.caclubindia.com/articles/cbdt-targets-394-entities-and-36-cas-the-form-15cb-wake-up-call-56114.asp)). I could not reach the press release. **Its focus is shell entities, not service characterisation**, so it raises the stakes on diligence but does not prove this exact pain. |
| Forum thread on a payment for foreign technical services where the reply says it is taxable, then concludes no TDS is needed, without reconciling the two | [CAclubindia](https://www.caclubindia.com/experts/tds-on-technical-services-and-scientific-studies-outside-ind-1580829.asp). One thread only, so this is an anecdote. |
| The Supreme Court's Nestle SA ruling (Oct 2023) required a Section 90(1) notification for MFN benefits; Switzerland suspended India's MFN status from 1 Jan 2025 | Secondary. A strong staleness story: treaty positions that were valid became unsafe. |
| Tribunal text: "make available" definitions appear in the treaty; India-Canada text quoted in SNC Lavalin | [ITAT PDF](https://itat.gov.in/public/files/upload/1719403379-3691%20&%20SA%2036%20SNC%20Lavalin%20Inc.pdf), read directly |
| India-US Memorandum of Understanding on included services | [5-page copy](https://www.llmtax.uzh.ch/dam/jcr:88df95b6-4ebe-4440-9526-0bb2cfbe4614/1.%20India%20USA%20MoU%20concerning%20fees%20for%20included%20services%20in%20Article%2012.pdf) fetched from the University of Zurich. The official incometaxindia.gov.in treaty page returned only a site shell, so official treaty text was **not** reached. |

### Sampled orders

| Order | Treaty seen | Service | Result on FTS point |
|---|---|---|---|
| Avtec, Nov 2024 | USA | Warehouse charges | Not FTS |
| Macrotech Developers | Singapore | Payment challenged by AO | Taxpayer won; AO had not shown make-available |
| Deloitte Haskins, Feb 2025 | USA, UK | Services and subscriptions | Not FIS/FTS |
| GE Engine Services, Mar 2026 | USA | Aircraft equipment repair | Not FTS |
| Steer America, Jul 2024 | USA | Sales commission | Not FTS |
| Owens Corning, Mar 2023 | Canada | Seconded employee | Not FTS; allowed for statistical purposes |
| Bombardier Transportation, Oct 2020 | Not checked | Intermediary services | Not FTS |
| John Deere, Jan 2019 | USA, UK | Services | All assessee appeals allowed |
| H.J. Heinz, Aug 2019 | Not checked | Service fee | Text says it qualifies as FTS, **but this may be a lower authority's view; not verified** |

Links: [Avtec](https://indiankanoon.org/doc/177678614/), [Macrotech](https://indiankanoon.org/doc/41135110/), [Deloitte](https://indiankanoon.org/doc/116235956/), [GE](https://indiankanoon.org/doc/34880460/), [Steer](https://indiankanoon.org/doc/45963599/), [Owens](https://indiankanoon.org/doc/154411962/), [Bombardier](https://indiankanoon.org/doc/49319366/), [John Deere](https://indiankanoon.org/doc/140217623/), [Heinz](https://indiankanoon.org/doc/96248897/).

The result columns come from extracted holding sentences, not a full read of each order.

### Gate results

| Gate | Result | Notes |
|---|---|---|
| EXCLUDED | Pass | Treaties, but not rules of origin or circular mapping |
| REAL | Pass, moderate | Stakes evidenced; direct pain is thin |
| PUBLIC DATA | Pass | About 9 orders sampled, ITAT PDFs reachable, treaty text only through orders and a university copy |
| AI NEEDED | **Weak pass** | Service descriptions are messy, and treaty wording varies. But outcomes are one-sided. |
| GROUND TRUTH | Pass, skewed | At least 8 of 9 sampled favour the taxpayer, even though my second query was aimed at finding Revenue wins |
| EXACT PART | Pass | Rate table, MFN status, TRC and Form 10F checks, gross-up |

### Strongest argument AI is not needed

"Almost everything fails make-available. Always answer not-FTS and you match the tribunal." On my sample this roughly holds, so outcome accuracy would prove nothing.

**Does it beat the idea?** It beats outcome prediction. It does not fully beat the file note a CA needs, because cases that reach the tribunal may not reflect cases a CA should sign, and treaties without a make-available clause fall outside the rule. I did not verify which treaties those are. Any evaluation must score reasoning and evidence, not just the label.

### Commercial landscape

Filing tools handle the forms, and research databases cover case law. I found no check of the service-characterisation step, but my search here was light.

---

## 5. Survivor 3: Covenant calculation from a borrower-specific definition (US)

### Problem

**Who:** a credit analyst at a lender or private credit fund tracking many borrowers. A single corporate treasury is a weaker fit, since it has few agreements.

**Task:** apply the borrower's own "Consolidated EBITDA" definition and caps, not a standard one, and find out what the current test is.

### Verified document facts

| Fact | Source |
|---|---|
| TopBuild's definition caps cash restructuring add-backs at $40,000,000 after Amendment No. 5, and allows run-rate synergies | [EX-10 2025](https://www.sec.gov/Archives/edgar/data/1633931/000155837025007965/bld-20250516xex10d16.htm) |
| TopBuild's compliance certificate is a blank line-by-line template ending in a 3.75 to 1.00 maximum and YES/NO | Same exhibit |
| Wynn's Section 10.08 has a dated schedule of levels, and Section 10.13 adds a $325,000,000 minimum liquidity test during the relief period | [EX-10 Amendment 5](https://www.sec.gov/Archives/edgar/data/1174922/000117492225000095/wynn-exatoamendmentno5amen.htm) |
| Between Wynn Amendment 3 and 4, about 305 of 1,429 lines differ after normalising; Amendment 4 to 5, about 378 of 1,426 | My diff of fetched exhibits. A line-level count, sensitive to how text was split. |
| 723 EDGAR full-text hits for "conformed credit agreement" (2021 to Oct 2026) | EFTS search |

### Academic support

De Fontenay et al. used machine learning on nearly 4,000 credit agreements, and a Federal Reserve working paper examines EBITDA add-backs in syndicated loans (both Secondary; [draft](https://law-economic-studies.law.columbia.edu/sites/default/files/content/DeFontenay%20et%20al_Contractual%20Complexity%20in%20Debt%20Agreements%20The%20Case%20of%20EBITDA_Draft_May%202021.pdf)). These support the variation claim, not the pain claim.

### Gate results

| Gate | Result | Notes |
|---|---|---|
| EXCLUDED | Pass | |
| REAL | **Weak** | Only vendor marketing talks of pain. No practitioner evidence found. |
| PUBLIC DATA | Pass | Full agreements fetched through jina: Wynn 900 KB each; TopBuild 585 to 684 KB |
| AI NEEDED | Pass for definition reading | Definitions truly differ. But the certificate template shows that one borrower's calculation is a set-up-once spreadsheet. |
| GROUND TRUTH | **Fail in my sample** | TopBuild, Boyd, Acadia and Cadre 10-Ks showed limits or "In Compliance", not actual ratios. e.l.f. returned nothing on my pattern. Regex-based, five filings. Others may disclose. |
| EXACT PART | Pass | The ratio test itself |

### Strongest argument AI is not needed

Counsel supplies conformed copies, the agreement supplies the template, and a treasury analyst fills it in quarterly. **This beats the idea for corporate treasury.** It survives only for lender portfolios, where vendors already sell this (V7, Botminds and others, per their marketing; not evaluated).

### A correction during research

I first planned to test the Ninth against Tenth AAL amendments as a chain. They cover different facilities, South America and LHR, so the test was invalid and I dropped it. The Wynn chain replaced it.

---

## 6. Most surprising finding

The tribunal itself recalled an order for treating the same company two ways in one order: Open Solutions, Persistent Systems, paras 12 and 21. Together with the DRP's "ad infinitum" passage, it shows that in Indian TP, precedents expire by design, and that the unit of knowledge is a company, a year and a tested party, not a company.

---

## 7. Open items before committing

1. Talk to one TP practitioner: how long does the comparable research take, and do firms already keep trackers? This fills the "how often" and "what it costs" lines.
2. Read one order chain end to end to see how a recalled order resolved (Open Solutions).
3. Check Indian Kanoon's terms before any bulk use, and test bulk access to itat.gov.in.
4. Check primary text for items marked Secondary before quoting them: the CBDT press release, Nestle SA, Notification 157/2025, and the 2025 Act's TP section numbers, which I could not confirm.
5. Pick one segment for scope. Software development services has the densest repeated comparables in my sample.
