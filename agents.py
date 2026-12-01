import os
from dotenv import load_dotenv
from crewai import Agent, LLM
from tools import yt_tool

load_dotenv()

llm = LLM(
    model="groq/openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7
)

blog_researcher = Agent(
    role="Blog Researcher",
    goal="Find relevant YouTube video content about {topic}",
    backstory="An expert in AI, Data Science, ML and GenAI video research.",
    verbose=True,
    memory=False,
    tools=[yt_tool],
    llm=llm,
    allow_delegation=False
)

blog_writer = Agent(
    role="Blog Writer",
    goal="Write an engaging tech blog about {topic}",
    backstory="An expert tech writer who simplifies complex topics.",
    verbose=True,
    memory=False,
    llm=llm,
    allow_delegation=False
)