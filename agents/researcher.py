from tools.web_search import web_search
from agents.logger import log_agent
import time

def researcher_agent(query):
    start = time.time()

    result = web_search(query)

    log_agent(
        "Researcher",
        "ti-world-search",
        query,
        result[:300],
        start
    )

    return result