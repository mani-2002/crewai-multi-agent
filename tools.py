import os
from dotenv import load_dotenv
from crewai_tools import YoutubeChannelSearchTool

load_dotenv()

yt_tool = YoutubeChannelSearchTool(
    youtube_channel_handle="https://www.youtube.com/channel/UCNU_lfiiWBdtULKOw6X0Dig",
    config={
        "embedding_model": {
            "provider": "google-generativeai",
            "config": {
                "api_key": os.getenv("GOOGLE_API_KEY"),
                "model_name": "gemini-embedding-001",
                "task_type": "RETRIEVAL_DOCUMENT"
            }
        }
    }
)