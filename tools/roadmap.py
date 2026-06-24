from langchain_core.tools import tool


@tool
def learning_roadmap(goal: str, level: str = "beginner", technologies: str = "") -> str:
    """
    Generate a personalized learning roadmap for a programming goal.
    Creates a structured, week-by-week plan tailored to the student's current level.
    Use when the user asks for a roadmap, learning path, or plan to achieve a goal
    (e.g., 'How do I become a backend developer?', 'roadmap for React').
    """
    tech_context = f"Technologies the student already knows: {technologies}" if technologies else ""
    return (
        f"ROADMAP_REQUEST|goal={goal}|level={level}\n"
        f"{tech_context}\n"
        "Generate a detailed learning roadmap with these sections:\n"
        "1. **Overview** – What this path covers and estimated time to complete\n"
        "2. **Prerequisites** – What the student must know before starting\n"
        "3. **Phase-by-phase plan** – Break into 3–5 phases, each with:\n"
        "   - Topics to learn\n"
        "   - Recommended resources (courses, docs, books)\n"
        "   - Mini-project to practice\n"
        "   - Estimated weeks\n"
        "4. **Final project idea** – A capstone project to demonstrate skills\n"
        "5. **Next steps** – What to learn after completing this roadmap\n"
        f"Calibrate complexity and resource recommendations for a {level} student."
    )
