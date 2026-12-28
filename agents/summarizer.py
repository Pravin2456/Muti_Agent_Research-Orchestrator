from tools.llm import ask_llm
from agents.logger import log_agent
import time

def summarizer_agent(content):
    start = time.time()

    prompt = f"""
Summarize the following research.

{content}
"""

    output = ask_llm(prompt)

    log_agent(
        "Summarizer",
        "ti-file-text",
        content[:200],
        output,
        start
    )

    return output