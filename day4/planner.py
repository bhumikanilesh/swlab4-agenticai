def create_plan(user_input):
    plan = []
    lowered_text = user_input.lower()

    if "average" in lowered_text:
        plan.append("extract_numbers")
        plan.append("compute_average")

    if "summarize" in lowered_text or "summary" in lowered_text:
        plan.append("summarize_result")

    return plan
