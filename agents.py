from crewai import Agent
from tools import yt_tool

blog_researcher = Agent(
    role = 'Blog researcher from youtube videos',
    goal = 'get the relevant video content for the topic {topic} from yt channel',
    verbose = True,
    memory = True,
    backstory = (
        'Expert in understanding videos in ai data science, machine learning and gen ai and providing suggestion'
    ),
    tools = [yt_tool],
    llm = llm,
    allow_delegation = True
)

blog_writer = Agent(
    role = 'Writer',
    goal = 'narrate compelling tech stories about the video {topic}',
    verbose = True,
    memory = True,
    backstory = (
        "with a flair for simplifying complex topics, you craft"
        "engaging narratives that captivate and educate, bringing new"
        "discoveries to light in an accessible manner"
    ),
    tools = [yt_tool],
    llm = llm
    allow_delegation = False
)