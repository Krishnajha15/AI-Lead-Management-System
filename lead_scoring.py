
def calculate_lead_score(
    urgency,
    budget_confirmed,
    interest_level,
    decision_maker
):
    """
    Calculate lead score out of 100.
    """

    score = 0

    # Purchase urgency
    if urgency == "High":
        score += 30
    elif urgency == "Medium":
        score += 15

    # Budget confirmation
    if budget_confirmed == "Yes":
        score += 25

    # Interest level
    if interest_level == "High":
        score += 25
    elif interest_level == "Medium":
        score += 15
    elif interest_level == "Low":
        score += 5

    # Decision maker identification
    if decision_maker == "Yes":
        score += 20

    # Assign priority
    if score >= 70:
        priority = "High"
    elif score >= 40:
        priority = "Medium"
    else:
        priority = "Low"

    return score, priority
