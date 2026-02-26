import streamlit as st
import os
import tempfile
from langchain_groq import ChatGroq
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import PromptTemplate

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="CareerOS - AI Resume Suite",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 CareerOS - AI Resume Evaluator")
st.write("Upload your resume and click evaluate to get an ATS-style report.")

# -----------------------------
# Sidebar - API Key
# -----------------------------
st.sidebar.header("🔑 API Configuration")
groq_api_key = st.sidebar.text_input("Enter Groq API Key", type="password")

if groq_api_key:
    os.environ["GROQ_API_KEY"] = groq_api_key

# -----------------------------
# File Upload
# -----------------------------
uploaded_file = st.file_uploader("Upload Resume (PDF only)", type=["pdf"])

# -----------------------------
# Evaluate Button
# -----------------------------
if st.button("🚀 Evaluate Resume"):

    if not groq_api_key:
        st.warning("Please enter your Groq API key in the sidebar.")
    
    elif not uploaded_file:
        st.warning("Please upload a resume PDF first.")

    else:
        try:
            # Save file temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
                tmp_file.write(uploaded_file.read())
                temp_path = tmp_file.name

            # Extract text from PDF
            loader = PyPDFLoader(temp_path)
            documents = loader.load()
            context = "\n\n".join(doc.page_content for doc in documents)

            # Initialize LLM
            chat = ChatGroq(
                model="qwen/qwen3-32b"
            )

            # Prompt Template
            prompt = PromptTemplate(
                input_variables=["context"],
                template="""
You are a senior ATS evaluator and hiring expert.

Analyze the resume strictly based on provided content.

RESUME:
{context}

Evaluation Criteria (Each out of 20):
1. Structure & Formatting
2. Technical Skills & Depth
3. Project Impact & Measurable Results
4. Work Experience Strength
5. Overall Professional Readiness

Guidelines:
- Be strict and realistic.
- Assume highly competitive market.
- Do NOT assume missing information.
- Do NOT show reasoning.
- Return only final structured output.

Return format:

Overall Score: X/100

Section-wise Scores:
- Structure & Formatting: X/20
- Technical Skills & Depth: X/20
- Project Impact & Measurable Results: X/20
- Work Experience Strength: X/20
- Overall Professional Readiness: X/20

Strengths:
- 
- 
- 

Weaknesses:
- 
- 
- 

Skills Identified:
- 

Missing / Recommended Skills to Reach 90+:
- 

Top 5 Specific Improvements:
1.
2.
3.
4.
5.

Best Career Path Suggestion:
"""
            )

            formatted_prompt = prompt.format(context=context)

            # Call Model
            with st.spinner("🔍 Evaluating Resume..."):
                response = chat.invoke(formatted_prompt)

            st.success("✅ Evaluation Complete!")
            st.markdown("## 📊 Resume Evaluation Report")
            st.markdown(response.content)

        except Exception as e:
            st.error(f"Error processing resume: {e}")