from langchain_core.messages import HumanMessage
from langgraph.errors import GraphRecursionError

from src.agent import create_research_agent
from src.config import MAX_AGENT_STEPS
from pathlib import Path
from datetime import datetime
import re

## to save the report as a markdown file
def save_report(query: str, report: str):
    """Save the research report as a Markdown file."""

    output_dir = Path(__file__).resolve().parent.parent / "outputs"
    output_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    safe_name = re.sub(r"[^a-zA-Z0-9]+", "_", query).strip("_")
    safe_name = safe_name[:50] or "research_report"

    filename = f"{safe_name}_{timestamp}.md"

    report_path = output_dir / filename

    report_path.write_text(report, encoding="utf-8")

    print(f"\nReport saved successfully: {report_path}")
    
    
    
def run_research(query: str):
    """Run the research agent and display its execution process."""

    print("=" * 70)
    print(f"RESEARCH QUERY: {query}")
    print("=" * 70)

    # Create Research Agent
    research_agent = create_research_agent()

    # Prepare Input
    inputs = {
        "messages": [HumanMessage(content=query)]
    }

    config = {
        "recursion_limit": MAX_AGENT_STEPS
    }

    final_response = ""
    seen = 0

    try:
        # Stream Agent Execution
        for chunk in research_agent.stream(
            inputs,
            config=config,
            stream_mode="values"
        ):

            new_messages = chunk["messages"][seen:]
            seen = len(chunk["messages"])

            for msg in new_messages:

                # Agent Messages
                if msg.type == "ai":
                    print(f"\n[DEBUG AI MESSAGE]: {msg!r}")

                    for tool_call in msg.tool_calls:
                        print(
                            f"\n[Agent Action] "
                            f"Calling Tool: {tool_call['name']}"
                        )

                        print(f"Arguments: {tool_call['args']}")

                    if msg.content and not msg.tool_calls:
                        final_response = msg.content

                # Tool Results
                elif msg.type == "tool":
                    print(f"\n[Tool Result: {msg.name}]")
                    print(msg.content)

                    # print(
                    #     f"\n[Tool Result: {msg.name}] "
                    #     f"{len(msg.content)} characters received"
                    # )

    except GraphRecursionError:
        print(
            "\nAgent reached the maximum execution limit. "
            "Try a simpler research question."
        )
        final_response = ""

    # Display Final Report
    print("\n" + "=" * 70)
    print("FINAL RESEARCH REPORT")
    print("=" * 70)

    if final_response:
        if isinstance(final_response, str):
            print(final_response)
        else:
            print(str(final_response))
        save_report(query, str(final_response))
    else:
        print("No final report was produced.")

    return final_response