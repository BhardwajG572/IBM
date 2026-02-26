import streamlit as st
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from core.llm import get_llm
from core.pdf_utils import extract_resume_text

def run_career_chat():
    llm = get_llm()

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
        st.session_state.resume_context = None

    resume_file = st.file_uploader("Upload Resume First", type="pdf")

    if resume_file and not st.session_state.resume_context:
        st.session_state.resume_context = extract_resume_text(resume_file)

    if not st.session_state.resume_context:
        st.warning("Upload resume to start chat.")
        return

    system_msg = SystemMessage(
        content=f"You are a career coach. Use this resume:\n{st.session_state.resume_context}"
    )

    for msg in st.session_state.chat_history:
        role = "user" if isinstance(msg, HumanMessage) else "assistant"
        with st.chat_message(role):
            st.markdown(msg.content)

    if prompt := st.chat_input("Ask about career..."):
        st.session_state.chat_history.append(HumanMessage(content=prompt))

        with st.chat_message("assistant"):
            messages = [system_msg] + st.session_state.chat_history
            response = llm.invoke(messages)
            st.markdown(response.content)

        st.session_state.chat_history.append(AIMessage(content=response.content))