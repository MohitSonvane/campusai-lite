from crewai import Task
from src.agents import planner_agent, information_agent, validation_agent

def create_tasks(query: str):
    plan_task = Task(
        description=f"Analyze and create a plan to answer this student query: {query}",
        expected_output="A step-by-step logical plan to retrieve the necessary information.",
        agent=planner_agent
    )

    fetch_task = Task(
        description=f"Execute the plan and fetch the required information for: {query}",
        expected_output="Raw data and facts answering the query.",
        agent=information_agent
    )

    validate_task = Task(
        description=f"Review the fetched data and format a final, accurate response for the query: {query}",
        expected_output="A clear, validated, and professional final answer for the student.",
        agent=validation_agent
    )

    return [plan_task, fetch_task, validate_task]