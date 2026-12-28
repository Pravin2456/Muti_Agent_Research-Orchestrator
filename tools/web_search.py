from tavily import TavilyClient
import os
import time
from dotenv import load_dotenv

load_dotenv()

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

def web_search(query):
    query = query.strip()[:500]
    for attempt in range(3):
        try:
            response = client.search(
                query=query,
                search_depth="basic",
                max_results=5
            )
            results = []
            for r in response["results"]:
                results.append(
                    f"""
TITLE: {r['title']}
URL: {r['url']}
CONTENT: {r['content']}
"""
                )
            return "\n".join(results)
        except Exception as e:
            if attempt == 2:
                return f"Web search failed: {e}"
            time.sleep(2)