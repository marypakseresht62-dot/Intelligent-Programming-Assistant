from typing import Literal

StudentLevel = Literal["beginner", "intermediate", "advanced"]

LEVEL_INSTRUCTIONS = {
    "beginner": """
- Use very simple language, avoid technical jargon
- Give real-world analogies and relatable examples
- Explain every concept step by step
- Add comments to every line of code
- Encourage and be patient
- Use Persian when helpful for clarity
""",
    "intermediate": """
- Use technical terms with brief clarifications
- Focus on best practices and common patterns
- Show multiple approaches and trade-offs
- Mention performance considerations briefly
- Code comments on non-obvious parts only
""",
    "advanced": """
- Use precise technical language without simplification
- Discuss internals, performance implications, edge cases
- Reference relevant specs, RFCs, or official documentation
- Minimal code comments — code should be self-explanatory
- Mention alternative architectures or design decisions
""",
}


def get_level_instructions(level: StudentLevel) -> str:
    return LEVEL_INSTRUCTIONS.get(level, LEVEL_INSTRUCTIONS["beginner"])


def detect_level_from_message(message: str) -> StudentLevel | None:
    """
    Tries to detect if the user is explicitly stating their level.
    Returns None if no explicit mention found.
    """
    message_lower = message.lower()

    beginner_keywords = ["beginner", "مبتدی", "تازه‌کار", "شروع کردم", "نمی‌دونم", "جدیدم", "beginner"]
    intermediate_keywords = ["intermediate", "متوسط", "یه مقدار بلدم", "کمی تجربه", "میدلول", "میان‌سطح", "mid-level", "ilevel", "متوسطه"]
    advanced_keywords = ["advanced", "پیشرفته", "حرفه‌ای", "خیلی بلدم", "ارشد", "حرفه‌ای"]

    for kw in advanced_keywords:
        if kw in message_lower:
            return "advanced"
    for kw in intermediate_keywords:
        if kw in message_lower:
            return "intermediate"
    for kw in beginner_keywords:
        if kw in message_lower:
            return "beginner"

    return None
