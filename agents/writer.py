from tools.llm import ask_llm
from agents.logger import log_agent
import time

def writer_agent(summary, critique="", language="English"):
    start = time.time()

    prompt = f"""
Write a professional report in {language}.

Summary:
{summary}

Critique:
{critique}
"""

    output = ask_llm(prompt)

    log_agent(
        "Writer",
        "ti-pencil",
        summary[:200],
        output,
        start
    )

    return output