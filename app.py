# import streamlit as st
# from agno.agent import Agent
# from agno.models.google import Gemini
# # from agno.tools.duckduckgo import DuckDuckGo
# from google.generativeai import upload_file,get_file
# import google.generativeai as genai

# import time 
# from pathlib import Path

# import tempfile
 
# from dotenv import load_dotenv
# load_dotenv()

# import os

# API_KEY = os.getenv("GOOGLE_API_KEY")

# if API_KEY:
#     genai.configure(api_key=API_KEY)
     
# st.set_page_config(
#     page_title="Multimodal AI Agent-Video Summarizer",
#     page_icon="",
#     layout="wide",
# )

# st.title("Phidata Multimodal AI Summarizer Agent")
# st.header("Powered by Gemini 2.0 Flash Exp")

# @st.cache_resource
# def initialize_agent():
#     return Agent(
#         name="Video AI Summarizer",
#         model=Gemini(id="gemini-2.0-flash-exp"),
#         # tools=[DuckDuckGo()],
#         markdown=True
#     )


# ##initialize the agent
# multi_modal_agent=initialize_agent()

# video_file=st.file_uploader("Upload a video file", type=["mp4","mov","avi"],help="Upload a video for AI summarization")

# if video_file:
#     with tempfile.NamedTemporaryFile(delete=False,suffix=".mp4") as temp_video:
#         temp_video.write(video_file.read())
#         video_path=temp_video.name

#     st.video(video_path, format="video/mp4", start_time=0)

#     user_query=st.text_area(
#         "What insights are you seeking from the video?",
#         placeholder="Ask anything about the video content. The AI agent will analyze and gather additional information",
#         help="provide specific questions or insights you want from the video"
#     )

#     if st.button("Summarize Video"):
#         if not user_query:
#             st.warning("Please enter a query to summarize the video.")
#         else:
#             try:
#                 with st.spinner("Processing the video and gathering insights..."):
#                     processed_video=upload_file(video_path)
#                     while processed_video.state.name=="PROCESSING":
#                         time.sleep(1)
#                         processed_video=get_file(processed_video.name)

#                     analysis_prompt=(
#                         f"""
#                         Analyze the uploaded video for content and context.
#                         Respons to the following query using video insights and supplementary web research
#                         {user_query}

#                         Provide a detailed, user-friendly, and actionable response. 
#                         """
#                     )

#                     response=multi_modal_agent.run(analysis_prompt,videos=[processed_video])

#                 st.subheader("Analysis Result")
#                 st.markdown(response.content)

#             except Exception as error:
#                 st.error(f"An error occured during analysis: {error}")
#             finally: 
#                 Path(video_path).unlink(missing_ok=True)

# else:
#     st.info("Upload a video file to begin analysis.")

# st.markdown(
#     """
#     <style>
#     .stTextArea textarea{
#     height:100px;
#     }
#     </style>
# """
# )


import os
import tempfile
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from agno.agent import Agent
from agno.models.google import Gemini

from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    st.error("GOOGLE_API_KEY not found.")
    st.stop()

client = genai.Client(api_key=API_KEY)

st.set_page_config(
    page_title="Video Summarizer",
    page_icon="🎥",
    layout="wide",
)

st.title("🎥 AI Video Summarizer")
st.header("Powered by Gemini 2.5 Flash")

agent = Agent(
    model=Gemini(id="gemini-2.5-flash"),
    markdown=True,
)

video = st.file_uploader(
    "Upload Video",
    type=["mp4", "mov", "avi"]
)

if video:

    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as f:
        f.write(video.read())
        video_path = f.name

    st.video(video_path)

    query = st.text_area(
        "Ask anything about the video"
    )

    if st.button("Analyze"):

        try:

            with st.spinner("Uploading video..."):

                uploaded = client.files.upload(file=video_path)

            prompt = f"""
Analyze this video carefully.

User Question:

{query}

Provide:

- Summary
- Key events
- Timeline
- Important insights
- Answer the user's question.
"""

            response = agent.run(
                prompt,
                videos=[uploaded],
            )

            st.markdown(response.content)

        except Exception as e:
            st.exception(e)

        finally:
            Path(video_path).unlink(missing_ok=True)





