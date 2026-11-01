from claim_review.models import AnswerType, ChecklistItem, RejectionReason

POLICY = ("policy_wording", "policy_certificate")

WAITING_PERIOD_CHECKLIST = (
    ChecklistItem(
        "waiting_clause",
        "Waiting Period clause",
        "Which clause sets the waiting period cited in the rejection letter? Give its number or title.",
        AnswerType.TEXT,
        POLICY,
    ),
    ChecklistItem(
        "waiting_months",
        "Length of the Waiting Period",
        "How many months is the waiting period set by that clause? Report the length as stated. "
        "Do not subtract any credit for earlier cover.",
        AnswerType.MONTHS,
        POLICY,
    ),
    ChecklistItem(
        "continuity_credit_months",
        "Continuity benefit from earlier cover",
        "Does the certificate credit this customer with earlier continuous cover? Give only the months credited.",
        AnswerType.MONTHS,
        POLICY,
        required=False,
    ),
    ChecklistItem(
        "waiver",
        "Waiver or reduction",
        "Is this waiting period waived for this customer in the certificate or an add-on? Answer yes or no.",
        AnswerType.YES_NO,
        POLICY,
        required=False,
    ),
    ChecklistItem(
        "cover_start",
        "Cover start date",
        "What cover start date does the certificate state? Report that date as written.",
        AnswerType.DATE,
        ("policy_certificate",),
    ),
    ChecklistItem(
        "break_in_cover",
        "Break in cover",
        "Was there any break or lapse in cover between the start date and admission? Answer yes or no.",
        AnswerType.YES_NO,
        ("policy_certificate", "rejection_letter"),
        required=False,
    ),
    ChecklistItem(
        "illness_treated",
        "Illness treated",
        "What illness was treated in this admission?",
        AnswerType.TEXT,
        ("hospital_summary",),
    ),
    ChecklistItem(
        "admission_date",
        "Admission date",
        "On what date was the patient admitted?",
        AnswerType.DATE,
        ("hospital_summary",),
    ),
    ChecklistItem(
        "illness_under_clause",
        "Illness falls under the clause",
        "Does the treated illness fall under the waiting period clause cited in the rejection letter? "
        "Answer yes or no, or unclear if the documents do not settle it.",
        AnswerType.YES_NO,
        ("policy_wording", "hospital_summary"),
        context=("rejection_letter",),
    ),
)

SHARED_ITEM_IDS = ("continuity_credit_months", "waiver", "cover_start", "break_in_cover", "illness_treated", "admission_date")
_SHARED = {item.id: item for item in WAITING_PERIOD_CHECKLIST if item.id in SHARED_ITEM_IDS}

PRE_EXISTING_DISEASE_CHECKLIST = (
    ChecklistItem(
        "rejection_basis",
        "Basis of the rejection",
        "Does the letter rely on the pre-existing disease waiting period, on non-disclosure or misrepresentation, "
        "or on fraud? Answer waiting_period, non_disclosure or fraud.",
        AnswerType.TEXT,
        ("rejection_letter",),
        choices=("waiting_period", "non_disclosure", "fraud"),
    ),
    ChecklistItem(
        "ped_definition",
        "Definition of Pre-Existing Disease",
        "Which clause defines pre-existing disease? Give its number or title.",
        AnswerType.TEXT,
        ("policy_wording",),
    ),
    ChecklistItem(
        "ped_exclusion",
        "Pre-Existing Disease exclusion clause",
        "Which clause excludes pre-existing diseases? Give its number or title.",
        AnswerType.TEXT,
        POLICY,
    ),
    ChecklistItem(
        "waiting_months",
        "Pre-Existing Disease Waiting Period",
        "How many months is the pre-existing disease waiting period? Report the length as stated. "
        "Do not subtract any credit for earlier cover.",
        AnswerType.MONTHS,
        POLICY,
    ),
    ChecklistItem(
        "moratorium_clause",
        "Moratorium clause",
        "Which clause describes the moratorium period? Give its number or title.",
        AnswerType.TEXT,
        ("policy_wording",),
        required=False,
    ),
    _SHARED["continuity_credit_months"],
    _SHARED["waiver"],
    _SHARED["cover_start"],
    _SHARED["break_in_cover"],
    _SHARED["illness_treated"],
    _SHARED["admission_date"],
    ChecklistItem(
        "condition_before_cover",
        "Condition existed before cover",
        "Do the records show that the condition relied on in the rejection letter was diagnosed or treated before "
        "the cover start date? Answer yes or no, or unclear if they do not settle it.",
        AnswerType.YES_NO,
        ("hospital_summary",),
        required=False,
        context=("rejection_letter", "policy_certificate"),
    ),
    ChecklistItem(
        "prior_condition_date",
        "Latest diagnosis or treatment before cover",
        "On what date before the cover start date was that condition most recently diagnosed or treated?",
        AnswerType.DATE,
        ("hospital_summary",),
        required=False,
        context=("rejection_letter", "policy_certificate"),
    ),
    ChecklistItem(
        "same_condition",
        "Illness is that condition or its complication",
        "Is the illness treated in this admission the same as, or a complication of, the condition relied on in the "
        "rejection letter? Answer yes or no, or unclear if the documents do not settle it.",
        AnswerType.YES_NO,
        ("hospital_summary",),
        required=False,
        context=("rejection_letter", "policy_certificate"),
    ),
    ChecklistItem(
        "declared_on_application",
        "Declared on the application",
        "Was this condition declared on the application form? Answer yes or no.",
        AnswerType.YES_NO,
        ("application_form",),
        required=False,
        context=("rejection_letter",),
    ),
)

CHECKLISTS = {
    RejectionReason.WAITING_PERIOD: WAITING_PERIOD_CHECKLIST,
    RejectionReason.PRE_EXISTING_DISEASE: PRE_EXISTING_DISEASE_CHECKLIST,
}
