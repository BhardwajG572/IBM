import streamlit as st
from core.llm import get_llm
from core.prompts import RESUME_CHECK_PROMPT
from core.pdf_utils import extract_resume_text

def run_resume_checker():
    llm = get_llm()

    resume_file = st.file_uploader("Upload Resume", type="pdf")

    if st.button("Evaluate Resume", type="primary"):

        resume_text = extract_resume_text(resume_file)

        chain = RESUME_CHECK_PROMPT | llm
        result = chain.invoke({"resume_text": resume_text})

        st.markdown(result.content)