"""
Conversation Summary Middleware
When message history grows beyond a threshold, summarizes older messages
and injects the summary as context so the LLM doesn't lose track.
"""

from langchain_openai import ChatOpenAI

# Token-based threshold (approximate: ~500 tokens per message average)
SUMMARY_THRESHOLD_TOKENS = 2000
SUMMARY_THRESHOLD = 5  # also trigger after this many messages (backup)


def should_summarize(messages: list) -> bool:
    """Check if summarization is needed based on message count or approximate tokens."""
    if len(messages) > SUMMARY_THRESHOLD:
        return True
    # Rough token estimate: ~4 chars per token
    total_chars = sum(len(m.get("content", "")) for m in messages)
    return total_chars > SUMMARY_THRESHOLD_TOKENS * 4


def summarize_conversation(messages: list, llm: ChatOpenAI) -> str:
    history_text = "\n".join(
        f"{m['role'].upper()}: {m['content']}" for m in messages
    )
    prompt = (
        "Summarize the following conversation between a student and a programming tutor. "
        "Focus on: what topics were covered, the student's level, any roadmap discussed, "
        "and key concepts explained. Be concise (max 200 words).\n\n"
        f"{history_text}"
    )
    response = llm.invoke(prompt)
    return response.content


def compress_history(messages: list, llm: ChatOpenAI) -> tuple[str, list]:
    """
    Returns (summary_text, recent_messages).
    Keeps the last 2 messages as-is and summarizes everything before them.
    Reduced from 4 to 2 to save tokens.
    """
    older = messages[:-2]
    recent = messages[-2:]
    summary = summarize_conversation(older, llm)
    return summary, recent
