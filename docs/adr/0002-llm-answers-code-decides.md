# The LLM answers Reading Questions and fixed Conditions decide the Verdict

The LLM never states a Verdict, and it does no date arithmetic in fixed checks. It answers narrow Reading Questions with quotes, and code turns those answers and exact date checks into Conditions that are True, False or Unknown. Any False gives Reason Not Supported, all True gives Reason Supported, and anything else gives Cannot Tell. This makes every Verdict traceable to a named Condition and repeatable from the same answers, and it shows whether a failure came from retrieval, reading or the Conditions.

## Considered Options

- **LLM gives the Verdict:** simple, but hard to audit and may miss a date check or a waiver.
- **Rules only:** repeatable, but code cannot tell whether an illness is a complication of an earlier condition.

## Why Conditions and not a table of rows

The first version was 20 ordered rows. Row order hid a real flaw: a missing date stopped the check before the waiver row, so a waiver that settled the claim gave Cannot Tell. Conditions have no order, so one False decides whatever else is unknown, and a new Rejection Reason adds Conditions rather than rows.

## Why one open Condition

Rejection reasons and clause exceptions cannot all be listed. Fixed Conditions alone would call a rejection supported when the clause itself had an exception nobody wrote a Condition for, such as "does not apply if the condition arises from an Accident". So every Rejection Reason also asks one open question, whether an exception applies, and the LLM must quote it. The fixed list keeps what must always be checked, and the open question catches the rest.

## Why Generated Checks can never say Reason Supported

Rejection reasons cannot all be listed, so a reason with no fixed checklist gets Generated Checks read from the cited clause. Here the LLM chooses what to check, and a missed check leaves no trace. So a Generated Check may raise a problem, proven by a quote, but all of them passing gives only Cannot Tell with no problem found. Fixed checklists are the tested upgrade for common reasons.

The LLM may calculate inside Generated Checks, and its working is kept on the Review. Code has no arithmetic set up for an unlisted reason, so banning calculation there would turn simple date questions into Cannot Tell. This gives up repeatability for those results, and only for those.

## Consequences

Cases decided on fairness rather than policy wording will fall to Cannot Tell or show up as failures, and the test results must say so.
