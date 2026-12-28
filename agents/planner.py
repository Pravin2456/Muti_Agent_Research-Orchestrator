from tools.llm import ask_llm
from agents.logger import log_agent
import time

def planner_agent(query, language="English"):
    start = time.time()

    prompt = f"""
You are a research planner.

Break this topic into exactly 3 research subtasks.

Topic:
{query}
"""

    output = ask_llm(prompt)

    log_agent(
        "Planner",
        "ti-list",
        query,
        output,
        start
    )

    return output