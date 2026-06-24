"""
Context Management Middleware
Stores and retrieves student context: level, technologies, roadmap, studied topics.
Uses LangGraph's MemorySaver via thread_id — this module provides helpers
to read/write structured context on top of that memory.
"""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class StudentContext:
    level: str = "beginner"
    technologies: list[str] = field(default_factory=list)
    current_roadmap: Optional[str] = None
    studied_topics: list[str] = field(default_factory=list)

    def to_prompt_section(self) -> str:
        # Only show last 5 studied topics to reduce token usage
        topics = ", ".join(self.studied_topics[-5:]) if self.studied_topics else "None yet"
        techs = ", ".join(self.technologies) if self.technologies else "Not specified"
        roadmap = self.current_roadmap[:100] + "..." if self.current_roadmap and len(self.current_roadmap) > 100 else self.current_roadmap or "Not set"
        return (
            f"Student Level: {self.level}\n"
            f"Favorite Technologies: {techs}\n"
            f"Current Roadmap: {roadmap}\n"
            f"Recently Studied Topics: {topics}"
        )

    def update_from_message(self, message: str, detected_level: Optional[str] = None):
        if detected_level:
            self.level = detected_level


# In-process store keyed by thread_id.
# When you switch to a database or Redis, replace this dict.
_context_store: dict[str, StudentContext] = {}


def get_context(thread_id: str) -> StudentContext:
    if thread_id not in _context_store:
        _context_store[thread_id] = StudentContext()
    return _context_store[thread_id]


def save_context(thread_id: str, ctx: StudentContext) -> None:
    _context_store[thread_id] = ctx


def add_studied_topic(thread_id: str, topic: str) -> None:
    ctx = get_context(thread_id)
    if topic not in ctx.studied_topics:
        ctx.studied_topics.append(topic)
    save_context(thread_id, ctx)


def set_technologies(thread_id: str, technologies: list[str]) -> None:
    ctx = get_context(thread_id)
    ctx.technologies = technologies
    save_context(thread_id, ctx)
