from langchain_core.prompts import PromptTemplate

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
Provide structured evaluation.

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