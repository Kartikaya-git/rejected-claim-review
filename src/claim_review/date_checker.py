import calendar
from datetime import date

from claim_review.models import DateCheck


def add_months(start: date, months: int) -> date:
    total = start.month - 1 + months
    year, month = start.year + total // 12, total % 12 + 1
    return date(year, month, min(start.day, calendar.monthrange(year, month)[1]))


def check_waiting_period(cover_start: date, admission_date: date, waiting_months: int, credit_months: int = 0) -> DateCheck:
    period_ends = add_months(cover_start, max(waiting_months - credit_months, 0))
    return DateCheck(
        cover_start=cover_start,
        admission_date=admission_date,
        waiting_months=waiting_months,
        credit_months=credit_months,
        period_ends=period_ends,
        period_passed=admission_date >= period_ends,
    )
