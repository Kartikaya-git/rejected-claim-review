from dataclasses import dataclass

from claim_review.models import DateCheck, ItemResult, ItemStatus, Verdict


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


def decide_waiting_period(items: dict[str, ItemResult], date_check: DateCheck | None) -> Outcome:
    blocking = [
        item.label
        for item in items.values()
        if item.status is ItemStatus.UNCLEAR or (item.required and item.status is ItemStatus.NOT_FOUND)
    ]
    if blocking or date_check is None:
        return Outcome(
            Verdict.CANNOT_TELL,
            "WP-1",
            "Check or obtain this evidence before deciding: " + ", ".join(blocking) + ".",
        )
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
