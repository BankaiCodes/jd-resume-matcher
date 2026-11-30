import time

import streamlit as st

from matcher import get_key, run_match
from prompts import PROMPT_V1, PROMPT_V2

JD = "Junior Python developer. Needs Python, REST APIs, SQL, Git. Docker is a plus."
TESTS = [
    {"name": "Good match", "resume": "Python, Git, REST APIs, SQL coursework, built a Flutter app with Firebase.", "jd": JD},
    {"name": "Weak match", "resume": "Fluent in HTML and CSS. Built a static portfolio page.", "jd": JD},
    {"name": "Junk input", "resume": "asdf qwer", "jd": JD},
]

st.title("Prompt comparison")
st.write("Runs prompt V1 (basic) and V2 (rules + example) on the same test cases.")

if st.button("Run comparison"):
    key = get_key()
    if not key:
        st.error("API key not found. Set GEMINI_API_KEY.")
    else:
        for t in TESTS:
            st.subheader(t["name"])
            c1, c2 = st.columns(2)
            for col, label, prompt in [(c1, "V1", PROMPT_V1), (c2, "V2", PROMPT_V2)]:
                with col:
                    st.markdown("**" + label + "**")
                    st.json(run_match(key, prompt, t["resume"], t["jd"]))
                time.sleep(2)
