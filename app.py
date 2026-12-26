import os

import streamlit as st
from dotenv import load_dotenv
from google import genai
from pypdf import PdfReader

load_dotenv(override=True)

st.set_page_config(page_title="AI Resume + Job Matcher", page_icon="🤖")
st.title("🤖 AI Resume + Job Matcher")
st.write(
    "Upload your resume, paste a job description, and get a match score, "
    "skill gaps, a 7-day learning plan, interview questions, and a cover letter."
)


def extract_pdf_text(uploaded_file) -> str:
    reader = PdfReader(uploaded_file)
    pages = []
    for page in reader.pages:
        text = page.extract_text() or ""
        pages.append(text)
    return "\n".join(pages).strip()


def analyze_resume(resume_text: str, job_description: str) -> str:
    if not os.getenv("GEMINI_API_KEY"):
        raise ValueError(
            "GEMINI_API_KEY is missing. Copy .env.example to .env and add your key."
        )

    client = genai.Client()  # reads GEMINI_API_KEY from the environment

    prompt = f"""
You are an expert hiring manager and career coach.
Compare the resume below with the job description.

RESUME:
{resume_text[:12000]}

JOB DESCRIPTION:
{job_description[:8000]}

Reply in clean Markdown with exactly these sections:

## Match Score
Give a score out of 100 and 2 lines explaining it.

## Matched Skills
Bullet list of skills from the job description that the resume already shows.

## Missing Skills
Bullet list of important skills the resume does not show yet.

## 5 Resume Improvements
Numbered list of specific, practical changes. Be concrete, not generic.

## Cover Letter
A tailored cover letter of about 120 words. Do not invent experience
that is not in the resume.

## 7-Day Skill Gap Plan
A practical day-by-day plan (Day 1 to Day 7) to close the most important
missing skills for THIS job. For each day give: the topic, one free resource
type to use (official docs, YouTube tutorial, or free course - name the topic
to search, do not invent URLs), and one small hands-on task that takes
under 2 hours. Keep it realistic for a fresher.

## Likely Interview Questions
10 interview questions this company is likely to ask for this role, based on
the job description. Mix technical questions with 2 project-based questions
about the candidate's own resume. For each question, add one short line on
what a good answer should cover.
"""

    last_error = None
    for model in ["gemini-3.5-flash-lite", "gemini-3.8-flash", "gemini-3.5-flash"]:
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt,
            )
            return response.text or "No response received. Please try again."
        except Exception as error:
            last_error = error
            continue
    raise last_error


uploaded_resume = st.file_uploader("Upload your resume (PDF)", type=["pdf"])
job_description = st.text_area(
    "Paste the job description",
    height=220,
    placeholder="Paste the full job description here...",
)

if st.button("Analyze my resume", type="primary"):
    if not uploaded_resume:
        st.warning("Please upload your resume PDF first.")
    elif not job_description.strip():
        st.warning("Please paste a job description first.")
    else:
        try:
            with st.spinner("Reading your resume and analyzing the match..."):
                resume_text = extract_pdf_text(uploaded_resume)
                if not resume_text:
                    st.error(
                        "I could not read text from that PDF. "
                        "Try a text-based PDF instead of a scanned image."
                    )
                else:
                    result = analyze_resume(resume_text, job_description)
                    st.success("Analysis complete")
                    st.markdown(result)
                    st.download_button(
                        "Download analysis",
                        data=result,
                        file_name="resume_analysis.md",
                        mime="text/markdown",
                    )
        except Exception as error:
            st.error(f"Something went wrong: {error}")

st.divider()
st.caption(
    "Built with Python, Streamlit, and the Gemini LLM API. "
    "Your API key stays in your local .env file and is never committed to GitHub."
)
