# Evidence is gathered from a fixed checklist, not by an agent

Each Rejection Reason has a fixed Evidence Checklist, and code searches for every Checklist Item. The Rejection Reason already tells us what to look for, so an LLM does not need to plan the search. This keeps every Review repeatable and auditable, makes sure a waiver check always runs, and turns missing evidence into an explicit Not Found.

## Considered Options

- **LLM-led hops:** flexible, but can skip a step and may differ between runs.
- **Following cross-references in code:** exact, but a sample of 7 policies showed too few explicit links to rely on.

## Consequences

Each new Rejection Reason needs a checklist written by someone who understands it.
