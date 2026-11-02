# Rejected Health Claim Review

A first-pass review of rejected Indian health insurance claims, so that a claims advisor can see whether the insurer's stated reason holds up against the policy and the customer's documents.

## Language

### People

**Claims Advisor**:
A person at an insurance broker who helps the broker's own Customers pursue rejected claims, and who makes the final decision on every Review.
_Avoid_: User, agent, reviewer

**Customer**:
A policyholder of the broker, or their family member, whose claim was rejected.
_Avoid_: Patient, client, claimant

**Advisor Decision**:
The Claims Advisor's recorded acceptance or correction of a Review, which is the only output used with a Customer.
_Avoid_: Approval, sign-off

### Rules

**Rule Version**:
A regulator rule with the dates it applied from and until, such as the Moratorium length or the Look-Back Limit.
_Avoid_: Current rule, policy rule

**Moratorium**:
The months of continuous cover after which a policy or claim cannot be contested for non-disclosure or misrepresentation, except for established fraud.
_Avoid_: Lock-in, grace period

**Look-Back Limit**:
How far before the policy began a diagnosis or treatment can be and still make a condition a Pre-Existing Disease.
_Avoid_: PED window

**Transition Flag**:
A warning on a Review that the Verdict would change depending on which Rule Version applies.
_Avoid_: Confidence score, risk alert

### Claims

**Rejection Reason**:
The ground the insurer states for refusing a claim. Only Pre-Existing Disease and Waiting Period are in scope.
_Avoid_: Denial code, rejection type

**Pre-Existing Disease**:
A condition diagnosed or treated before cover started and within the Look-Back Limit.
_Avoid_: PED, prior illness

**Rejection Basis**:
How the insurer relies on a Pre-Existing Disease: its Waiting Period, non-disclosure, or fraud.
_Avoid_: Sub-reason

**Waiting Period**:
A stretch of continuous cover that must pass before the policy pays for a given illness or treatment.
_Avoid_: Cooling period, lock-in

**Review**:
The tool's first-pass assessment of one rejected claim, for a Claims Advisor to accept or correct.
_Avoid_: Decision, adjudication, ruling

**Verdict**:
The conclusion of a Review, based only on the Customer File: Reason Supported, Reason Not Supported, or Cannot Tell.
_Avoid_: Insurer right, insurer wrong, win probability

**Evidence Checklist**:
The fixed list of items that must be looked for when reviewing a given Rejection Reason.
_Avoid_: Hops, plan, query list

**Checklist Item**:
One entry on an Evidence Checklist, recorded in a Review as found with its source, or as Not Found.
_Avoid_: Step, hop

**Retry Hop**:
One further search for a required Checklist Item that came back Not Found, using a query the LLM writes for that gap.
_Avoid_: Agent loop, re-ranking

**Illness Aliases**:
Other names for the illness treated, such as the everyday name for a medical term, used only to search a policy.
_Avoid_: Synonym expansion, query rewrite

**Search Trace**:
The record of what was searched for a Checklist Item, which clauses came back, and why the search stopped.
_Avoid_: Log, hop history

**Reading Question**:
A narrow question an LLM answers from the documents, with a supporting quote or "unclear".
_Avoid_: Prompt, judgement call

**Condition**:
One thing that must hold for a rejection to stand, worked out by code from Checklist Items, Reading Question answers and exact date checks. Each is True, False or Unknown. Any False gives Reason Not Supported, all True gives Reason Supported, and anything else gives Cannot Tell. All True means the checks found no problem, not that the rejection is proven right.
_Avoid_: Decision logic, scoring model, Verdict Table

**Generated Check**:
A fact the LLM says a rejection needs, read from the cited clause when the Rejection Reason has no fixed checklist. It is checked like a Checklist Item, but it is not tested, so it can raise a problem and can never give Reason Supported.
_Avoid_: Dynamic checklist

### Testing

**Judgement Test**:
A case built from a real ombudsman award or court order, with its conclusion removed, that checks whether a Review reaches the same result for the same reason.
_Avoid_: Real test, accuracy test

**Link-Following Test**:
A case built from a real policy wording plus a labelled synthetic document, with a planted trap, that checks whether a Review finds the clause a plain search would miss.
_Avoid_: Synthetic test, retrieval test

### Documents

**Customer File**:
The documents the Customer can give the Claims Advisor: rejection letter, policy wording, policy certificate, hospital records and bills, and the application form if available.
_Avoid_: Claim bundle, case file

**Insurer-Only Evidence**:
Material held only by the insurer, such as an investigator's report, its doctor's opinion or internal claim notes.
_Avoid_: Internal file
