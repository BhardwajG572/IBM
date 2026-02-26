# 🚀 CareerOS – AI Resume Toolkit

CareerOS is a multi-service AI platform built using **Streamlit, LangChain, Groq, and Pydantic** that helps job seekers optimize their job applications using structured LLM intelligence.

It provides:

- ✉️ AI-powered Cover Letter generation  
- 📊 ATS-style Resume–Job Description matching  
- 🔍 Standalone Resume evaluation  
- 💬 Personalized AI Career Coach chatbot  

Designed with modular architecture and structured output validation to ensure reliability and production-level behavior.

---

## 🧠 Key Features

### ✉️ Cover Letter Generator
- Generates 300–400 word professional cover letters  
- Strict resume-to-job alignment  

---

### 📊 Resume Matcher (ATS Intelligence Dashboard)
- Match Score (0–100)
- ATS Compatibility Score
- Matched Keywords
- Missing Keywords
- Strength Summary
- Improvement Suggestions
- Interactive visualization (metrics + progress bars)

Uses structured LLM output via **Pydantic schema validation** for reliability.

---

### 🔍 Resume Checker
- Resume-only evaluation
- Strengths & weaknesses breakdown
- Skill gap identification
- Career improvement suggestions

---

### 💬 Career Coach Chatbot
- Resume-aware conversational assistant
- Interview preparation guidance
- Career direction insights
- Session-based context memory

---

## 🏗️ System Architecture

CareerOS follows a layered LLM application architecture.

![alt text](architecture.png)

## 🔐 Security & Stability Considerations

- API keys stored in environment variables

- Resume text truncated to prevent token explosion

- File size limit enforced (5MB)

- Structured output validation prevents parsing errors


## 📈 Future Improvements

- Embedding-based semantic similarity scoring

- Resume keyword heatmap

- Radar chart visualization

- Database integration (user history tracking)

- FastAPI backend separation

- Cloud deployment (AWS / GCP)