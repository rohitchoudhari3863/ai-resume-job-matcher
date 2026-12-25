# AI Resume + Job Matcher

An LLM API project built with Python, Streamlit, and the Gemini API.

**Live demo:** https://ai-resume-job-matcher-inn.streamlit.app

Upload a resume PDF, paste a job description, and the app returns:

- A match score out of 100
- Matched skills
- Missing skills
- 5 specific resume improvements
- A tailored cover letter
- **A 7-day skill-gap learning plan** with daily topics and hands-on tasks
- **10 likely interview questions** for that role, with answer guidance

## Tech stack

- Python
- Streamlit (web UI)
- Google Gemini LLM API (`google-genai`)
- PyPDF (resume text extraction)
- python-dotenv (API key handling)

## How to run locally

1. Clone this repository and open the folder.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Get a free API key from Google AI Studio.
4. Copy `.env.example` to `.env` and add your key:

   ```text
   GEMINI_API_KEY=your_api_key_here
   ```

5. Run the app:

   ```bash
   streamlit run app.py
   ```

6. Open the local URL Streamlit shows in your browser.

## What I learned

- Integrating an LLM API into a real application
- Prompt engineering for structured, useful output
- Extracting text from PDF documents
- Building and deploying a web UI with Streamlit
- Keeping API keys secure with environment variables

## Future improvements

- ATS keyword score
- Multiple job description comparison
- Resume bullet-point rewriter
- Downloadable PDF analysis report
