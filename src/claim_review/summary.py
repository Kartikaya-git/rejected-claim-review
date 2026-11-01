from dataclasses import dataclass

from claim_review.models import ItemResult, ItemStatus, RejectionReason, Review

REASON_NAMES = {
    RejectionReason.WAITING_PERIOD: "Waiting Period",
    RejectionReason.PRE_EXISTING_DISEASE: "Pre-Existing Disease",
    RejectionReason.OTHER: "Other",
}
CLAUSE_ITEMS = ("waiting_clause", "ped_exclusion")
ROW_EVIDENCE = {
    "WP-3": "waiver",
    "WP-4": "illness_under_clause",
    "WP-5": "waiting_months",
    "WP-6": "waiting_months",
    "PE-4": "waiver",
    "PE-6": "same_condition",
    "PE-7": "prior_condition_date",
    "PE-8": "moratorium_clause",
    "PE-9": "declared_on_application",
    "PE-10": "declared_on_application",
    "PE-11": "waiting_months",
    "PE-12": "waiting_months",
}


@dataclass(frozen=True)
class ReviewSummary:
    rejection_reason: str
    clause_cited: str | None
    verdict: str
    why: str
    clause_quote: str | None
    clause_location: str | None
    next_step: str
    table_row: str | None


def _found(review: Review, item_id: str) -> ItemResult | None:
    item = next((i for i in review.items if i.id == item_id), None)
    return item if item and item.status is ItemStatus.FOUND else None


def _period_reason(review: Review) -> str:
    check = review.date_check
    credit = f", with {check.credit_months} months of credit" if check.credit_months else ""
    state = "was complete" if check.period_passed else "was not complete"
    return (
        f"The Waiting Period is {check.applied_months} months{credit}, so it ends on {check.period_ends}. "
        f"Admission was on {check.admission_date}, so it {state}."
    )


def _why(review: Review) -> str:
    row = review.table_row
    missing = [i.label for i in review.items if i.required and i.status is not ItemStatus.FOUND]
    missing += [i.label for i in review.items if i.status is ItemStatus.UNCLEAR and not i.required]
    if row in ("WP-5", "WP-6", "PE-11", "PE-12"):
        return _period_reason(review)
    reasons = {
        "WP-1": "Evidence is missing or unclear: " + ", ".join(missing) + ".",
        "PE-1": "Evidence is missing or unclear: " + ", ".join(missing) + ".",
        "WP-2": "A break in cover was found, so continuous cover cannot be confirmed.",
        "PE-3": "A break in cover was found, so continuous cover cannot be confirmed.",
        "WP-3": "The Customer File shows a waiver of this Waiting Period.",
        "PE-4": "The Customer File shows a waiver of this Waiting Period.",
        "WP-4": "The illness treated does not appear to fall under the cited clause.",
        "PE-2": "The letter alleges fraud, which this tool does not assess.",
        "PE-5": "The Customer File shows no earlier condition.",
        "PE-6": "The illness treated does not appear to be the earlier condition or its complication.",
        "PE-7": "The latest recorded diagnosis or treatment falls before the Look-Back Limit.",
        "PE-8": "The Moratorium appears complete, and the rejection relies on non-disclosure.",
        "PE-9": "The application form shows the condition was declared.",
        "PE-10": "The condition came before cover and was not declared on the application form.",
        "PE-13": "The rejection relies on non-disclosure, and the application form is not available.",
        "PE-14": "The length of the Waiting Period was not found.",
    }
    return reasons.get(row, "The Rejection Reason could not be identified.")


def summarise(review: Review) -> ReviewSummary:
    reason = REASON_NAMES.get(review.rejection_reason, "Not identified")
    if review.reason_not_covered:
        return ReviewSummary(reason, None, "Reason Not Covered", "This tool reviews only Pre-Existing Disease and Waiting Period rejections.", None, None, review.next_step, None)
    cited = next((found.value for i in CLAUSE_ITEMS if (found := _found(review, i))), None)
    evidence = _found(review, ROW_EVIDENCE.get(review.table_row, ""))
    return ReviewSummary(
        reason,
        cited,
        review.verdict.value,
        _why(review),
        evidence.quote if evidence else None,
        (evidence.location or evidence.source) if evidence else None,
        review.next_step,
        review.table_row,
    )


def format_summary(review: Review) -> str:
    s = summarise(review)
    lines = ["First-pass review, not advice or a decision.", "", f"Rejection reason: {s.rejection_reason}"]
    if s.clause_cited:
        lines.append(f"Clause in question: {s.clause_cited}")
    lines += [f"Verdict: {s.verdict}", f"Why: {s.why}"]
    if s.clause_quote:
        lines.append(f'Clause relied on: "{s.clause_quote}" ({s.clause_location})')
    lines.append(f"Next step: {s.next_step}")
    if review.transition_flag:
        lines.append(f"Transition Flag: {review.transition_flag}")
    if s.table_row:
        lines.append(f"Table row: {s.table_row}")
    return "\n".join(lines)
