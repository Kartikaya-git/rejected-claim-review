# The LLM answers Reading Questions and a fixed table decides the Verdict

The LLM never states a Verdict or does date arithmetic. It answers narrow Reading Questions with quotes, and a fixed Verdict Table combines those answers with exact date checks. This makes every Verdict traceable to a table row and repeatable from the same answers, and it shows whether a failure came from retrieval, reading or the table.

## Considered Options

- **LLM gives the Verdict:** simple, but hard to audit and may miss a date check or a waiver.
- **Rules only:** repeatable, but code cannot tell whether an illness is a complication of an earlier condition.

## Consequences

Cases decided on fairness rather than policy wording will fall to Cannot Tell or show up as failures, and the test results must say so.
