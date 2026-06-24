from langchain_core.tools import tool


@tool
def quiz_generator(topic: str, level: str = "beginner") -> str:
    """
    Generate a quiz with 5 multiple-choice questions about a programming topic.
    Adjusts difficulty based on student level (beginner, intermediate, advanced).
    Use when the user asks for a quiz, test, or practice questions about a topic.
    """
    # The LLM itself will generate the quiz — this tool just structures the prompt.
    # The agent calls this tool and the result goes back to the LLM for final formatting.
    return (
        f"QUIZ_REQUEST|topic={topic}|level={level}\n"
        "Generate 5 multiple-choice questions. Each question must have:\n"
        "- The question text\n"
        "- Options A, B, C, D\n"
        "- The correct answer\n"
        "- A brief explanation of why it's correct\n"
        f"Difficulty: {level}. For beginner: conceptual and definitional. "
        "For intermediate: practical and code-reading. "
        "For advanced: deep internals, edge cases, performance."
    )
