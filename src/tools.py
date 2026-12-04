from langchain_tavily import TavilySearch

from langchain_community.tools import (
    WikipediaQueryRun,
    ArxivQueryRun
)

from langchain_community.utilities import (
    WikipediaAPIWrapper,
    ArxivAPIWrapper
)

from src.config import MAX_SEARCH_RESULTS, TAVILY_API_KEY


# 1. Web Search Tool
web_search_tool = TavilySearch(
    max_results=MAX_SEARCH_RESULTS,
    name="web_search",
    api_key=TAVILY_API_KEY
)


# 2. Academic Research Tool
arxiv_wrapper = ArxivAPIWrapper(
    top_k_results=3,
    doc_content_chars_max=2000
)

arxiv_tool = ArxivQueryRun(
    api_wrapper=arxiv_wrapper,
    name="arxiv_academic_search",
    description=(
        "Search academic and research papers on ArXiv. "
        "Best for scientific, AI, physics, math, and CS queries."
    )
)


# 3. Wikipedia Search Tool
wiki_wrapper = WikipediaAPIWrapper(
    top_k_results=2,
    doc_content_chars_max=2000
)

wiki_tool = WikipediaQueryRun(
    api_wrapper=wiki_wrapper,
    name="wikipedia_search",
    description=(
        "Search Wikipedia for detailed summaries, history, "
        "background concepts, definitions, and biographies."
    )
)


# Collect All Research Tools
research_tools = [
    web_search_tool,
    arxiv_tool,
    wiki_tool
]


def get_research_tools():
    """Return all configured research tools."""
    return research_tools