from langgraph.prebuilt import create_react_agent

from src.llm import initialize_llm
from src.tools import get_research_tools
from src.prompts import SYSTEM_PROMPT


def create_research_agent():
    """Build and return the autonomous research agent."""

    llm = initialize_llm()
    tools = get_research_tools()

    agent = create_react_agent(
        model=llm,
        tools=tools,
        prompt=SYSTEM_PROMPT
    )

    return agent