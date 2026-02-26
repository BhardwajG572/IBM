from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import tempfile
from typing import List
from pydantic import BaseModel, Field

from langchain_groq import ChatGroq
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import PromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

# ───────────────────────────────────────────────
# PAGE CONFIG
# ───────────────────────────────────────────────
st.set_page_config(
    page_title="CareerOS",
    page_icon="📄",
    layout="wide",
)

st.title("🚀 CareerOS – AI Resume Toolkit")
st.markdown("All-in-one resume intelligence system.")

# ───────────────────────────────────────────────
# API CONFIG
# ───────────────────────────────────────────────
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    st.error("❌ GROQ_API_KEY missing. Add it to .env.")
    st.stop()

# ───────────────────────────────────────────────
# LLM INIT
# ───────────────────────────────────────────────
@st.cache_resource
def get_llm():
    return ChatGroq(
        model="llama-3.1-8b-instant",
        groq_api_key=GROQ_API_KEY,
        temperature=0.2,
        max_tokens=1500,
    )

llm = get_llm()

# ───────────────────────────────────────────────
# PDF LOADER
# ───────────────────────────────────────────────
@st.cache_data
def extract_resume_text(uploaded_file):
    if uploaded_file.size > 5 * 1024 * 1024:
        return "FILE_TOO_LARGE"

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.getvalue())
        tmp_path = tmp.name

    try:
        loader = PyPDFLoader(tmp_path)
        docs = loader.load()
        text = "\n\n".join(doc.page_content for doc in docs)
        return text[:8000]
    finally:
        os.unlink(tmp_path)

# ───────────────────────────────────────────────
# PROMPTS
# ───────────────────────────────────────────────
COVER_LETTER_PROMPT = PromptTemplate.from_template("""
Write a 300–400 word professional cover letter.
Match resume strictly to JD.
Do NOT invent facts.

Job Description:
{job_description}

Resume:
{resume_text}
""")

RESUME_MATCH_PROMPT = PromptTemplate.from_template("""
You are an ATS resume scoring engine.

Analyze the resume against the job description.
Provide a structured evaluation including scoring,
keyword analysis, and improvement suggestions.

Job Description:
{job_description}

Resume:
{resume_text}
""")

RESUME_CHECK_PROMPT = PromptTemplate.from_template("""
Evaluate resume standalone.

Score: X/100
Strengths:
Weaknesses:
Missing Skills:
Next Career Advice:

Resume:
{resume_text}
""")

# ───────────────────────────────────────────────
# STRUCTURED SCHEMA
# ───────────────────────────────────────────────
class ResumeMatchSchema(BaseModel):
    match_score: int = Field(description="Overall match score out of 100")
    overall_match_percent: int
    ats_score: int
    matched_keywords: List[str]
    missing_keywords: List[str]
    strength_summary: str
    improvement_suggestions: List[str]

# ───────────────────────────────────────────────
# SIDEBAR
# ───────────────────────────────────────────────
st.sidebar.title("🛠️ Services")

tool = st.sidebar.radio("Select Service:", [
    "✉️ Cover Letter",
    "📊 Resume Matcher",
    "🔍 Resume Checker",
    "💬 Career Coach"
])

# ───────────────────────────────────────────────
# TOOL 1 — COVER LETTER
# ───────────────────────────────────────────────
if tool == "✉️ Cover Letter":

    job_desc = st.text_area("Paste Job Description", height=250)
    resume_file = st.file_uploader("Upload Resume (PDF)", type="pdf")

    if st.button("Generate Cover Letter", type="primary"):

        if not job_desc or not resume_file:
            st.warning("Provide both JD and Resume.")
            st.stop()

        resume_text = extract_resume_text(resume_file)

        if resume_text == "FILE_TOO_LARGE":
            st.error("File too large (max 5MB).")
            st.stop()

        with st.spinner("Generating..."):
            chain = COVER_LETTER_PROMPT | llm
            result = chain.invoke({
                "job_description": job_desc,
                "resume_text": resume_text
            })

            st.text_area("Generated Cover Letter", result.content, height=400)
            st.download_button("Download", result.content, "cover_letter.txt")

# ───────────────────────────────────────────────
# SERVICE 2 — RESUME MATCHER
# ───────────────────────────────────────────────
elif tool == "📊 Resume Matcher":

    st.header("📊 Resume Intelligence Dashboard")

    job_desc = st.text_area("Paste Job Description", height=250)
    resume_file = st.file_uploader("Upload Resume", type="pdf")

    if st.button("Analyze Match", type="primary"):

        if not job_desc or not resume_file:
            st.warning("Provide JD and Resume.")
            st.stop()

        resume_text = extract_resume_text(resume_file)

        with st.spinner("Running ATS Analysis..."):

            structured_llm = llm.with_structured_output(ResumeMatchSchema)
            structured_chain = RESUME_MATCH_PROMPT | structured_llm

            data = structured_chain.invoke({
                "job_description": job_desc,
                "resume_text": resume_text
            })

        # ───────── METRICS ─────────
        col1, col2, col3 = st.columns(3)

        col1.metric("🎯 Match Score", f"{data.match_score}/100")
        col2.metric("📈 Overall Match", f"{data.overall_match_percent}%")
        col3.metric("🤖 ATS Score", f"{data.ats_score}/100")

        st.divider()

        # ───────── PROGRESS BARS ─────────
        st.subheader("Score Breakdown")

        st.progress(data.match_score / 100)
        st.caption("Match Score")

        st.progress(data.ats_score / 100)
        st.caption("ATS Compatibility")

        st.divider()

        # ───────── KEYWORDS ─────────
        st.subheader("Keyword Analysis")
        colA, colB = st.columns(2)

        with colA:
            st.markdown("### ✅ Matched Keywords")
            for word in data.matched_keywords:
                st.markdown(f"<span style='color:green'>• {word}</span>", unsafe_allow_html=True)

        with colB:
            st.markdown("### ❌ Missing Keywords")
            for word in data.missing_keywords:
                st.markdown(f"<span style='color:red'>• {word}</span>", unsafe_allow_html=True)

        st.divider()

        # ───────── SUMMARY ─────────
        st.subheader("Strength Summary")
        st.info(data.strength_summary)

        st.subheader("Improvement Suggestions")
        for suggestion in data.improvement_suggestions:
            st.markdown(f"• {suggestion}")

# ───────────────────────────────────────────────
# SERVICE 3 — RESUME CHECKER
# ───────────────────────────────────────────────
elif tool == "🔍 Resume Checker":

    resume_file = st.file_uploader("Upload Resume", type="pdf")

    if st.button("Evaluate Resume", type="primary"):

        if not resume_file:
            st.warning("Upload resume.")
            st.stop()

        resume_text = extract_resume_text(resume_file)

        with st.spinner("Evaluating..."):
            chain = RESUME_CHECK_PROMPT | llm
            result = chain.invoke({"resume_text": resume_text})
            st.markdown(result.content)

# ───────────────────────────────────────────────
# SERVICE 4 — CAREER COACH
# ───────────────────────────────────────────────
elif tool == "💬 Career Coach":

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
        st.session_state.resume_context = None

    resume_file = st.file_uploader("Upload Resume First", type="pdf")

    if resume_file and not st.session_state.resume_context:
        st.session_state.resume_context = extract_resume_text(resume_file)

    if not st.session_state.resume_context:
        st.warning("Upload resume to start chat.")
        st.stop()

    system_msg = SystemMessage(
        content=f"You are a career coach. Use this resume:\n{st.session_state.resume_context}"
    )

    for msg in st.session_state.chat_history:
        role = "user" if isinstance(msg, HumanMessage) else "assistant"
        with st.chat_message(role):
            st.markdown(msg.content)

    if prompt := st.chat_input("Ask about career, interviews, resume..."):

        st.session_state.chat_history.append(HumanMessage(content=prompt))

        with st.chat_message("assistant"):
            messages = [system_msg] + st.session_state.chat_history
            response = llm.invoke(messages)
            st.markdown(response.content)

        st.session_state.chat_history.append(AIMessage(content=response.content))

# ───────────────────────────────────────────────
# FOOTER
# ───────────────────────────────────────────────
st.markdown("---")
st.caption("Powered by CareerOS – AI Resume Toolkit • Built for serious job hunters")

