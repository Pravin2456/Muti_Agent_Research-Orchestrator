from agents.planner import planner_agent
from agents.researcher import researcher_agent
from agents.summarizer import summarizer_agent
from agents.writer import writer_agent

query = "Research about AI agents"

# 1. Plan
plan = planner_agent(query)

# 2. Research
research = researcher_agent(query)

# 3. Summarize
summary = summarizer_agent(research)

# 4. Write Final Report
final_report = writer_agent(summary)

print(final_report)

# Save report
with open("outputs/report.txt", "w", encoding="utf-8") as f:
    f.write(final_report)