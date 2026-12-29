import os
from crewai import Agent, LLM
from src.tools import university_info_tool

gemini_llm = LLM(
    model="gemini/gemini-3.1-flash-lite",
    api_key=os.environ.get("GOOGLE_API_KEY"),
    temperature=0.2,  # Keeps answers direct, factual, and faster
)

planner_agent = Agent(
    role="Planner Agent",
    goal="Quickly outline the exact information needed to answer the student's query.",
    backstory="You are a concise university assistant who turns student questions into a brief, 1-2 step lookup plan.",
    verbose=False,
    allow_delegation=False,
    max_iter=2,
    max_retry_limit=1,
    llm=gemini_llm,
)

information_agent = Agent(
    role="Information Agent",
    goal="Fetch accurate university data using the provided tool based on the plan.",
    backstory="You are a university database specialist who extracts precise information without unnecessary steps.",
    verbose=False,
    tools=[university_info_tool],
    allow_delegation=False,
    max_iter=3,  # Allows tool call + final response without endless looping
    max_retry_limit=1,
    llm=gemini_llm,
)

validation_agent = Agent(
    role="Validation Agent",
    goal="Verify the fetched information and present a clear, professional final answer to the student.",
    backstory="You are a quality assurance expert who delivers concise, accurate university answers.",
    verbose=False,
    allow_delegation=False,
    max_iter=2,
    max_retry_limit=1,
    llm=gemini_llm,
)