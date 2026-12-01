# JD-Resume Matcher

A small web app that compares a resume with a job description using an LLM (Google Gemini) and returns a match score, missing skills, rewritten bullets and likely interview questions.

**Live app:** [https://jd-resume-matcher-tv4suyah5ygrbcjrktswws.streamlit.app/]

## How it works
1. You paste a resume and a job description.
2. A system prompt tells the model to use only facts in the resume and to answer in strict JSON.
3. The app parses the JSON and shows the results. Invalid or empty output is handled with a clear error message.
4. A second page runs two prompt versions on the same test cases so the difference is visible.

## Prompt versions
- **V1:** basic instruction only.
- **V2:** role, rules (never invent skills), exact JSON format, and one example.

### What I observed (fill in after you run the comparison)
- What V1 got wrong: [Returned conversational text instead of valid JSON, breaking the parser; gave inconsistent scoring across runs]
- What V2 fixed: [Enforced strict JSON output without markdown fences so the app parses reliably]
- What I would improve: [Add semantic matching for synonyms & include few short examples for edge cases]

## Known limits
- Uses a free API quota, so heavy use may hit rate limits.
- Text input only.
- The score is an estimate and not a hiring decision.

## Run it yourself
```
pip install -r requirements.txt
export GEMINI_API_KEY="your-key"
streamlit run app.py
```
The API key is stored in environment variables or Streamlit secrets and is never committed to the code.
