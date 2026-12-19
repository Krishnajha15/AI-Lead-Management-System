
from datetime import date, datetime


def classify_followup(status, last_contacted, next_followup):

    # Exclude completed or unsuccessful leads
    if status in ["Converted", "Lost"]:
        return "Not Required"

    today = date.today()

    # Check whether a follow-up date exists
    if next_followup:

        try:
            followup_date = date.fromisoformat(
                str(next_followup)[:10]
            )

        except (ValueError, TypeError):
            return "Invalid Date"

        if followup_date < today:
            return "Overdue"

        elif followup_date == today:
            return "Due Today"

        else:
            return "Upcoming"

    # No date is scheduled and lead was never contacted
    if not last_contacted:
        return "Needs Initial Contact"

    return "Not Scheduled"


def get_followup_summary(leads):

    summary = {
        "Overdue": 0,
        "Due Today": 0,
        "Needs Initial Contact": 0,
        "Upcoming": 0
    }

    for lead in leads:

        status = lead[9]
        last_contacted = lead[12]
        next_followup = lead[13]

        category = classify_followup(
            status,
            last_contacted,
            next_followup
        )

        if category in summary:
            summary[category] += 1

    return summary
