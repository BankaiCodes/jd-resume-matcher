import streamlit as st

from matcher import get_key, run_match
from prompts import PROMPT_V2

st.title("JD-Resume Matcher")
st.caption("Paste your resume and a job description. Do not paste phone numbers or other personal details.")

resume = st.text_area("Your resume (text)", height=220)
jd = st.text_area("Job description", height=220)

if st.button("Analyze"):
    key = get_key()
    if not key:
        st.error("API key not found. Set GEMINI_API_KEY.")
    else:
        with st.spinner("Analyzing..."):
            result = run_match(key, PROMPT_V2, resume, jd)
        if "error" in result:
            st.error(result["error"])
        else:
            st.metric("Match score", f"{result.get('score', '?')}/100")
            st.subheader("Missing skills")
            for s in result.get("missing_skills", []):
                st.write("- " + str(s))
            st.subheader("Rewritten bullets")
            for b in result.get("rewritten_bullets", []):
                st.write("- " + str(b))
            st.subheader("Likely interview questions")
            for q in result.get("interview_questions", []):
                st.write("- " + str(q))
