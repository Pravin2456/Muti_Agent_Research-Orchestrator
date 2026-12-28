from tools.llm import ask_llm
from agents.logger import log_agent
import time

def critic_agent(summary):
    start = time.time()

    prompt = f"""
Review this summary.

{summary}

Give:
- Issues
- Fixes

End with:
VERDICT: APPROVED
or
VERDICT: NEEDS REVISION
"""

    output = ask_llm(prompt)

    log_agent(
        "Critic",
        "ti-shield-check",
        summary[:200],
        output,
        start
    )

    return output