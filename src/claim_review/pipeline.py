from dataclasses import replace
from datetime import date

from claim_review.checklists import CHECKLISTS
from claim_review.date_checker import check_cover
from claim_review.evidence import dates_in, months_in, quote_in_source
from claim_review.models import (
    Answer,
    AnswerType,
    ChecklistItem,
    CustomerFile,
    DateCheck,
    ItemResult,
    ItemStatus,
    Passage,
    RejectionReason,
    Review,
    Verdict,
)
from claim_review.reader import Reader, ReadingQuestion
from claim_review.rules import RULE_VERSIONS, RuleVersion, active_rule_sets, rule_set
from claim_review.verdict_table import Outcome, decide_pre_existing_disease, decide_waiting_period

DECIDERS = {
    RejectionReason.WAITING_PERIOD: (decide_waiting_period, "specific_max_waiting_months"),
    RejectionReason.PRE_EXISTING_DISEASE: (decide_pre_existing_disease, "ped_max_waiting_months"),
}

REJECTION_REASON_QUESTION = ReadingQuestion(
    "rejection_reason",
    "What reason does the letter state for rejecting the claim? Answer pre_existing_disease if it relies on an illness "
    "that existed before cover, even if it also mentions a waiting period. Answer waiting_period if it relies on a "
    "waiting period for a named illness or treatment, with no claim that it existed before cover. Otherwise answer other.",
    AnswerType.TEXT,
)


def _candidates(sources: tuple[str, ...], documents: dict[str, str]) -> list[Passage]:
    return [Passage(name, documents[name]) for name in sources if documents[name].strip()]


def _pick(values_in_quote: set, stated) -> object | None:
    """Code reads the value from the quote, and the model's value only chooses between several."""
    if len(values_in_quote) == 1:
        return next(iter(values_in_quote))
    return stated if stated in values_in_quote else None


def _parse_date(value: str | None) -> date | None:
    try:
        return date.fromisoformat(value or "")
    except ValueError:
        return None


def _proven_value(item: ChecklistItem, answer: Answer) -> str | None:
    """The value a quote proves, or None if it proves nothing."""
    if item.choices:
        return answer.value if answer.value in item.choices else None
    if item.answer_type is AnswerType.DATE:
        picked = _pick(dates_in(answer.quote or ""), _parse_date(answer.value))
        return picked.isoformat() if picked else None
    if item.answer_type is AnswerType.MONTHS:
        stated = int(answer.value) if (answer.value or "").isdigit() else None
        picked = _pick(months_in(answer.quote or ""), stated)
        return str(picked) if picked is not None else None
    if item.answer_type is AnswerType.YES_NO:
        return answer.value if answer.value in ("yes", "no") else None
    return answer.value or None


def _evidence_problem(item: ChecklistItem, answer: Answer, documents: dict[str, str]) -> str | None:
    if answer.is_unclear or answer.is_not_found:
        return None
    if answer.source not in item.sources or not quote_in_source(answer.quote, documents[answer.source]):
        return "Quote did not match the source."
    if _proven_value(item, answer) is None:
        return "Value is not shown in the quote."
    return None


def _check_item(item: ChecklistItem, documents: dict[str, str], reader: Reader) -> ItemResult:
    result = {"id": item.id, "label": item.label, "required": item.required}
    if not _candidates(item.sources, documents):
        return ItemResult(status=ItemStatus.NOT_FOUND, note="Document not provided.", **result)
    passages = _candidates(item.sources + item.context, documents)

    question = ReadingQuestion(item.id, item.question, item.answer_type)
    answer = reader.answer(question, passages)
    problem = _evidence_problem(item, answer, documents)
    if problem:
        answer = reader.answer(question, passages)
        problem = _evidence_problem(item, answer, documents)

    if answer.is_unclear:
        return ItemResult(status=ItemStatus.UNCLEAR, **result)
    if answer.is_not_found:
        return ItemResult(status=ItemStatus.NOT_FOUND, **result)
    if problem:
        return ItemResult(status=ItemStatus.NOT_FOUND, note=problem, **result)
    return ItemResult(
        status=ItemStatus.FOUND, value=_proven_value(item, answer), quote=answer.quote, source=answer.source, **result
    )


def _read_rejection_reason(documents: dict[str, str], reader: Reader) -> RejectionReason | None:
    passages = _candidates(("rejection_letter",), documents)
    if not passages:
        return None
    answer = reader.answer(REJECTION_REASON_QUESTION, passages)
    if answer.is_unclear or answer.is_not_found:
        return None
    if not quote_in_source(answer.quote, documents["rejection_letter"]):
        return None
    try:
        return RejectionReason(answer.value)
    except ValueError:
        return None


def _flag_shared_quote(items: dict[str, ItemResult]) -> None:
    """A Waiting Period and a credit are separate facts, so one line cannot prove both."""
    length, credit = items["waiting_months"], items["continuity_credit_months"]
    if length.status is ItemStatus.FOUND and credit.status is ItemStatus.FOUND and length.quote == credit.quote:
        items["waiting_months"] = replace(
            length, status=ItemStatus.UNCLEAR, note="Same quote was used for the credit, so the length needs checking."
        )


def _date_check(
    items: dict[str, ItemResult], rules: dict[str, RuleVersion], cap_rule: str
) -> DateCheck | None:
    needed = [items[i] for i in ("cover_start", "admission_date", "waiting_months")]
    if any(item.status is not ItemStatus.FOUND for item in needed):
        return None
    credit = items["continuity_credit_months"]
    return check_cover(
        date.fromisoformat(items["cover_start"].value),
        date.fromisoformat(items["admission_date"].value),
        int(items["waiting_months"].value),
        int(credit.value) if credit.status is ItemStatus.FOUND else 0,
        rules[cap_rule].value,
        rules["moratorium_months"].value,
    )


def _rule_sets(items: dict[str, ItemResult]) -> list[dict[str, RuleVersion]]:
    admission = items["admission_date"]
    if admission.status is ItemStatus.FOUND:
        return active_rule_sets(date.fromisoformat(admission.value))
    return [rule_set(max(r.valid_from for r in RULE_VERSIONS if r.valid_from))]


def _transition_flag(primary: Outcome, others: list[Outcome]) -> str | None:
    for other in others:
        if other.verdict is not primary.verdict:
            return (
                f"These dates fall in the 2024 transition. Under the older Rule Version this would be "
                f"{other.verdict.value}. Check which version applies to this product."
            )
    return None


def review_claim(customer_file: CustomerFile, reader: Reader) -> Review:
    documents = customer_file.documents()
    reason = _read_rejection_reason(documents, reader)
    if reason is None:
        return Review(
            Verdict.CANNOT_TELL,
            None,
            "The Rejection Reason could not be identified. Read the rejection letter, or ask the insurer to state it.",
        )
    checklist = CHECKLISTS.get(reason)
    if checklist is None:
        return Review(
            None,
            reason,
            "This Rejection Reason is not covered by this tool. Review it manually.",
            reason_not_covered=True,
        )

    results = [_check_item(item, documents, reader) for item in checklist]
    by_id = {result.id: result for result in results}
    _flag_shared_quote(by_id)

    decide, cap_rule = DECIDERS[reason]
    rule_sets = _rule_sets(by_id)
    checks = [_date_check(by_id, rules, cap_rule) for rules in rule_sets]
    outcomes = [decide(by_id, check, rules) for check, rules in zip(checks, rule_sets)]
    outcome = outcomes[-1]
    return Review(
        outcome.verdict,
        reason,
        outcome.next_step,
        list(by_id.values()),
        checks[-1],
        outcome.row,
        rule_versions=list(rule_sets[-1].values()),
        transition_flag=_transition_flag(outcome, outcomes[:-1]),
    )
