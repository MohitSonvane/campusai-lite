from crewai import Crew, Process
from src.agents import planner_agent, information_agent, validation_agent
from src.tasks import create_tasks


def run_campus_ai(query: str) -> str:
    if not query or not query.strip():
        return "⚠️ Entry query is empty. Please provide a valid question."

    tasks = create_tasks(query)

    campus_crew = Crew(
        agents=[planner_agent, information_agent, validation_agent],
        tasks=tasks,
        process=Process.sequential,
        max_rpm=15,      # Faster than 4; avoids artificial 15s delays
        verbose=False,
    )

    result = campus_crew.kickoff()
    return result.raw