import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))


import streamlit as st
from core.logger import logger
from services.cover_letter import run_cover_letter
from services.resume_matcher import run_resume_matcher
from services.resume_checker import run_resume_checker
from services.career_chat import run_career_chat




st.set_page_config(page_title="CareerOS", layout="wide")

logger.info("Application started")

st.title("🚀 CareerOS – AI Resume Toolkit")

tool = st.sidebar.radio("Select Service:", [
    "Cover Letter",
    "Resume Matcher",
    "Resume Checker",
    "Career Coach"
])

logger.info(f"Service selected: {tool}")

if tool == "Cover Letter":
    run_cover_letter()
elif tool == "Resume Matcher":
    run_resume_matcher()
elif tool == "Resume Checker":
    run_resume_checker()
elif tool == "Career Coach":
    run_career_chat()