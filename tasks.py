from crewai import Task
from agents import blog_researcher, blog_writer

research_task = Task(
    description=(
        "Find the YouTube video about {topic} from the channel. "
        "Retrieve its content and prepare detailed research notes."
    ),
    expected_output="A detailed three-paragraph research report based on the video.",
    agent=blog_researcher
)

write_task = Task(
    description=(
        "Use the research from the previous task to write a blog "
        "about {topic}. Explain the concepts clearly with examples."
    ),
    expected_output="A well-structured and engaging technical blog post.",
    agent=blog_writer,
    output_file="new-blog-post.md"
)