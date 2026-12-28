import time

# Global agent log - shared across all agents
agent_log = []

def log_agent(agent_name: str, icon: str, input_text: str, output_text: str, start_time: float):
    """Log an agent's activity for the transparency dashboard."""
    elapsed = round(time.time() - start_time, 2)
    agent_log.append({
        "agent": agent_name,
        "icon": icon,
        "input": input_text[:300] + "..." if len(input_text) > 300 else input_text,
        "output": output_text[:500] + "..." if len(output_text) > 500 else output_text,
        "time": elapsed,
        "status": "done"
    })

def clear_log():
    """Clear the log before a new run."""
    agent_log.clear()