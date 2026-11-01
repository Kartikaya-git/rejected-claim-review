from dataclasses import replace
from datetime import date

from claim_review.checklists import CHECKLISTS
from claim_review.date_checker import check_waiting_period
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
from claim_review.verdict_table import decide_waiting_period

REJECTION_REASON_QUESTION = ReadingQuestion(
    "rejection_reason",
    "What reason does the letter state for rejecting the claim? Answer waiting_period, pre_existing_disease or other.",
    AnswerType.TEXT,
)


def _candidates(sources: tuple[str, ...], documents: dict[str, str]) -> list[Passage]:
    return [Passage(name, documents[name]) for name in sources if documents[name].strip()]


def _value_is_proven(item: ChecklistItem, answer: Answer) -> bool:
    if item.answer_type is AnswerType.DATE:
        try:
            return date.fromisoformat(answer.value or "") in dates_in(answer.quote or "")
        except ValueError:
            return False
    if item.answer_type is AnswerType.MONTHS:
        return (answer.value or "").isdigit() and int(answer.value) in months_in(answer.quote or "")
    if item.answer_type is AnswerType.YES_NO:
        return answer.value in ("yes", "no")
    return bool(answer.value)


def _evidence_problem(item: ChecklistItem, answer: Answer, documents: dict[str, str]) -> str | None:
    if answer.is_unclear or answer.is_not_found:
        return None
    if answer.source not in item.sources or not quote_in_source(answer.quote, documents[answer.source]):
        return "Quote did not match the source."
    if not _value_is_proven(item, answer):
        return "Value is not shown in the quote."
    return None


def _check_item(item: ChecklistItem, documents: dict[str, str], reader: Reader) -> ItemResult:
    result = {"id": item.id, "label": item.label, "required": item.required}
    passages = _candidates(item.sources, documents)
    if not passages:
        return ItemResult(status=ItemStatus.NOT_FOUND, note="Document not provided.", **result)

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
    return ItemResult(status=ItemStatus.FOUND, value=answer.value, quote=answer.quote, source=answer.source, **result)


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


def _date_check(items: dict[str, ItemResult]) -> DateCheck | None:
    needed = [items[i] for i in ("cover_start", "admission_date", "waiting_months")]
    if any(item.status is not ItemStatus.FOUND for item in needed):
        return None
    credit = items["continuity_credit_months"]
    return check_waiting_period(
        date.fromisoformat(items["cover_start"].value),
        date.fromisoformat(items["admission_date"].value),
        int(items["waiting_months"].value),
        int(credit.value) if credit.status is ItemStatus.FOUND else 0,
    )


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
    date_check = _date_check(by_id)
    outcome = decide_waiting_period(by_id, date_check)
    return Review(outcome.verdict, reason, outcome.next_step, list(by_id.values()), date_check, outcome.row)
