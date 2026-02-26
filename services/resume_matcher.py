import streamlit as st
from core.llm import get_llm
from core.prompts import RESUME_MATCH_PROMPT
from core.schemas import ResumeMatchSchema
from core.pdf_utils import extract_resume_text

def run_resume_matcher():
    llm = get_llm()

    job_desc = st.text_area("Paste Job Description", height=250)
    resume_file = st.file_uploader("Upload Resume", type="pdf")

    if st.button("Analyze Match", type="primary"):

        resume_text = extract_resume_text(resume_file)

        structured_llm = llm.with_structured_output(ResumeMatchSchema)
        chain = RESUME_MATCH_PROMPT | structured_llm

        data = chain.invoke({
            "job_description": job_desc,
            "resume_text": resume_text
        })

        st.metric("Match Score", f"{data.match_score}/100")
        st.metric("ATS Score", f"{data.ats_score}/100")