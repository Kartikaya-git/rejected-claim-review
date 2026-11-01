from dataclasses import dataclass

from datetime import date

from claim_review.date_checker import within_look_back
from claim_review.models import DateCheck, ItemResult, ItemStatus, Verdict
from claim_review.rules import RuleVersion


@dataclass(frozen=True)
class Outcome:
    verdict: Verdict
    row: str
    next_step: str


def _is_yes(items: dict[str, ItemResult], item_id: str) -> bool:
    item = items[item_id]
    return item.status is ItemStatus.FOUND and item.value == "yes"


def _is_no(items: dict[str, ItemResult], item_id: str) -> bool:
    item = items[item_id]
    return item.status is ItemStatus.FOUND and item.value == "no"


def _rejected_answer(item: ItemResult) -> bool:
    """The model answered, but the evidence failed. That is unknown, not absent."""
    return item.status is ItemStatus.NOT_FOUND and (item.note or "").startswith(("Quote did not", "Value is not"))


def _blocking_items(items: dict[str, ItemResult]) -> list[str]:
    return [
        item.label
        for item in items.values()
        if item.status is ItemStatus.UNCLEAR
        or (item.required and item.status is ItemStatus.NOT_FOUND)
        or _rejected_answer(item)
    ]


def _cannot_tell_row(row: str, blocking: list[str]) -> Outcome:
    return Outcome(Verdict.CANNOT_TELL, row, "Check or obtain this evidence before deciding: " + ", ".join(blocking) + ".")


def decide_waiting_period(
    items: dict[str, ItemResult], date_check: DateCheck | None, rules: dict[str, RuleVersion]
) -> Outcome:
    blocking = _blocking_items(items)
    if blocking or date_check is None:
        return _cannot_tell_row("WP-1", blocking)
    if _is_yes(items, "break_in_cover"):
        return Outcome(
            Verdict.CANNOT_TELL,
            "WP-2",
            "A break in cover was found. Confirm the dates of continuous cover with the insurer.",
        )
    if _is_yes(items, "waiver"):
        return Outcome(
            Verdict.REASON_NOT_SUPPORTED,
            "WP-3",
            "The Customer File shows a waiver. Raise it with the insurer, citing the quoted term.",
        )
    if _is_no(items, "illness_under_clause"):
        return Outcome(
            Verdict.REASON_NOT_SUPPORTED,
            "WP-4",
            "The illness does not appear to fall under the cited clause. Ask the insurer to explain how it applies.",
        )
    if date_check.period_passed:
        return Outcome(
            Verdict.REASON_NOT_SUPPORTED,
            "WP-6",
            "The Waiting Period appears complete on these dates. Ask the insurer to confirm the dates it used.",
        )
    return Outcome(
        Verdict.REASON_SUPPORTED,
        "WP-5",
        "The Customer File supports the stated reason. Confirm there is no other evidence of earlier cover or a waiver.",
    )


def decide_pre_existing_disease(
    items: dict[str, ItemResult], date_check: DateCheck | None, rules: dict[str, RuleVersion]
) -> Outcome:
    condition_known = _is_yes(items, "condition_before_cover") or items["prior_condition_date"].status is ItemStatus.FOUND
    blocking = _blocking_items(items)
    if condition_known and items["same_condition"].status is ItemStatus.NOT_FOUND and not blocking:
        blocking.append(items["same_condition"].label)
    if blocking or date_check is None:
        return _cannot_tell_row("PE-1", blocking)

    basis = items["rejection_basis"].value
    if basis == "fraud":
        return Outcome(
            Verdict.CANNOT_TELL,
            "PE-2",
            "The letter alleges fraud, which only established evidence can settle. Review this manually.",
        )
    if _is_yes(items, "break_in_cover"):
        return Outcome(
            Verdict.CANNOT_TELL,
            "PE-3",
            "A break in cover was found. Confirm the dates of continuous cover with the insurer.",
        )
    if _is_yes(items, "waiver"):
        return Outcome(
            Verdict.REASON_NOT_SUPPORTED,
            "PE-4",
            "The Customer File shows a waiver. Raise it with the insurer, citing the quoted term.",
        )
    if not condition_known:
        return Outcome(
            Verdict.REASON_NOT_SUPPORTED,
            "PE-5",
            "The Customer File shows no earlier condition. Ask the insurer for the evidence it relied on.",
        )
    if _is_no(items, "same_condition"):
        return Outcome(
            Verdict.REASON_NOT_SUPPORTED,
            "PE-6",
            "The treated illness does not appear linked to the earlier condition. Ask the insurer to explain the link.",
        )
    prior = items["prior_condition_date"]
    if prior.status is ItemStatus.FOUND and not within_look_back(
        date.fromisoformat(prior.value), date_check.cover_start, rules["ped_look_back_months"].value
    ):
        return Outcome(
            Verdict.REASON_NOT_SUPPORTED,
            "PE-7",
            "The latest recorded diagnosis or treatment falls before the look-back limit. Check for later records.",
        )
    if basis == "non_disclosure":
        return _decide_non_disclosure(items, date_check)
    if date_check.period_ends is None:
        return Outcome(
            Verdict.CANNOT_TELL,
            "PE-14",
            "Check or obtain this evidence before deciding: the length of the Waiting Period.",
        )
    if date_check.period_passed:
        return Outcome(
            Verdict.REASON_NOT_SUPPORTED,
            "PE-11",
            "The Waiting Period appears complete on these dates. Ask the insurer to confirm the dates it used.",
        )
    return Outcome(
        Verdict.REASON_SUPPORTED,
        "PE-12",
        "The Customer File supports the stated reason. Confirm there is no waiver or earlier cover to credit.",
    )


def _decide_non_disclosure(items: dict[str, ItemResult], date_check: DateCheck) -> Outcome:
    if date_check.moratorium_complete:
        return Outcome(
            Verdict.REASON_NOT_SUPPORTED,
            "PE-8",
            "The Moratorium appears complete, so non-disclosure may not be relied on without established fraud.",
        )
    declared = items["declared_on_application"]
    if declared.status is not ItemStatus.FOUND:
        return Outcome(
            Verdict.CANNOT_TELL,
            "PE-13",
            "Obtain the application form to see what was declared.",
        )
    if declared.value == "yes":
        return Outcome(
            Verdict.REASON_NOT_SUPPORTED,
            "PE-9",
            "The application form shows the condition was declared. Raise this with the insurer.",
        )
    return Outcome(
        Verdict.REASON_SUPPORTED,
        "PE-10",
        "The Customer File supports non-disclosure. Check when the Customer knew of the condition.",
    )
