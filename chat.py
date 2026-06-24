from langchain_openai import ChatOpenAI
from middleware.student_level import detect_level_from_message
from middleware.context import get_context, save_context
from middleware.summarizer import should_summarize, compress_history

TECHNOLOGIES = ["React", "Python", "FastAPI", "Django", "JavaScript", "TypeScript",
                "LangChain", "SQL", "Docker", "Git", "Node.js", "Vue", "Next.js"]

ROADMAP_KEYWORDS = ["roadmap", "مسیر یادگیری", "learning path", "چطور یاد بگیرم", "از کجا شروع کنم"]


def update_context(thread_id: str, user_message: str, response: str):
    ctx = get_context(thread_id)

    # track studied topics
    for keyword in TECHNOLOGIES:
        if keyword.lower() in user_message.lower() and keyword not in ctx.studied_topics:
            ctx.studied_topics.append(keyword)

    # track favorite technologies
    for keyword in TECHNOLOGIES:
        if keyword.lower() in user_message.lower() and keyword not in ctx.technologies:
            ctx.technologies.append(keyword)

    # track current roadmap
    for keyword in ROADMAP_KEYWORDS:
        if keyword.lower() in user_message.lower():
            ctx.current_roadmap = response[:200]
            break

    save_context(thread_id, ctx)


def chat(agent, user_message: str, thread_id: str, message_history: list) -> str:
    # --- Student Level Middleware ---
    detected_level = detect_level_from_message(user_message)
    ctx = get_context(thread_id)

    if detected_level:
        ctx.level = detected_level
        save_context(thread_id, ctx)

    # Build context prefix with student level
    level_prefix = f"[Student Level: {ctx.level.upper()}] "

    # --- Conversation Summary Middleware ---
    # Only pass the new message - history is stored in checkpointer!
    # This significantly reduces token usage
    messages_to_send = [{"role": "user", "content": level_prefix + user_message}]

    if should_summarize(message_history):
        llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0,
            base_url="https://api.metisai.ir/openai/v1",
        )
        summary, recent = compress_history(message_history, llm)
        summary_prefix = f"[Conversation summary so far: {summary}]\n\n"
        # Include summary context with the new message
        messages_to_send = [{"role": "user", "content": level_prefix + summary_prefix + user_message}]

    # --- Run Agent ---
    config = {"configurable": {"thread_id": thread_id}}
    result = agent.invoke({"messages": messages_to_send}, config=config)
    response = result["messages"][-1].content

    # --- Context Management Middleware ---
    update_context(thread_id, user_message, response)

    return response
