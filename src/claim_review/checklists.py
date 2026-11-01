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
        "On what date did this customer's continuous cover start?",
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
    ),
)

CHECKLISTS = {RejectionReason.WAITING_PERIOD: WAITING_PERIOD_CHECKLIST}
