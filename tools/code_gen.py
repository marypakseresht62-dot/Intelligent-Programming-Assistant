from langchain_core.tools import tool


@tool
def code_generator(topic: str, level: str = "beginner") -> str:
    """
    Generate educational code examples for a given programming topic or task.
    Adjusts code complexity and comment verbosity based on student level.
    Use when the user asks to generate code, see an example, or wants to learn
    how to implement something (e.g., 'show me a FastAPI CRUD example').
    """
    return (
        f"CODE_REQUEST|topic={topic}|level={level}\n"
        "Generate a clear, working code example. Guidelines:\n"
        "- beginner: heavily commented, simple structure, no advanced patterns\n"
        "- intermediate: key comments, uses common patterns, mentions alternatives\n"
        "- advanced: minimal comments, idiomatic, discusses trade-offs and performance\n"
        "Always include: a short explanation before the code, the code block, "
        "and 2-3 bullet points on how to extend or improve it."
    )
