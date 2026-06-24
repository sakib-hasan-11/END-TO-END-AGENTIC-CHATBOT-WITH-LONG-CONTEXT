


def fact_to_text(fact_memory: dict) -> str:

    MEMORY_FIELDS = [
        "career_goals",
        "preferences",
        "skills",
        "projects",
        "current_focus",
    ]

    text = ""

    for key in MEMORY_FIELDS:

        values = fact_memory.get(key, [])

        if not values:
            continue

        text += f"{key.replace('_', ' ').title()}:\n"

        for value in values:
            text += f"- {value}\n"

        text += "\n"

    return text