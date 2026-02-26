import streamlit as st
from core.llm import get_llm
from core.prompts import COVER_LETTER_PROMPT
from core.pdf_utils import extract_resume_text

def run_cover_letter():
    llm = get_llm()

    job_desc = st.text_area("Paste Job Description", height=250)
    resume_file = st.file_uploader("Upload Resume (PDF)", type="pdf")

    if st.button("Generate Cover Letter", type="primary"):

        resume_text = extract_resume_text(resume_file)

        chain = COVER_LETTER_PROMPT | llm
        result = chain.invoke({
            "job_description": job_desc,
            "resume_text": resume_text
        })

        st.text_area("Generated Cover Letter", result.content, height=400)