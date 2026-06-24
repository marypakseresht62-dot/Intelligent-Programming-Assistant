import dotenv
from pathlib import Path
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver

from tools.quiz import quiz_generator
from tools.code_gen import code_generator
from tools.github_review import github_reviewer
from tools.roadmap import learning_roadmap
from prompts.system_prompt import DEFAULT_SYSTEM_PROMPT

dotenv.load_dotenv(Path(__file__).parent / ".env")


def build_agent():
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
        base_url="https://api.metisai.ir/openai/v1",
    )

    tavily_tool = TavilySearch(max_results=3)
    tavily_tool.name = "web_search"
    tavily_tool.description = (
        "Search the internet for up-to-date programming tutorials, documentation, "
        "or resources. Use when the student asks for current info or learning resources."
    )

    tools = [quiz_generator, code_generator, github_reviewer, learning_roadmap, tavily_tool]

    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=DEFAULT_SYSTEM_PROMPT,
        checkpointer=MemorySaver(),
    )
    return agent
