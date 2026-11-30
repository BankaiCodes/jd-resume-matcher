import streamlit as st

st.set_page_config(page_title="JD-Resume Matcher")

pg = st.navigation([
    st.Page("matcher_page.py", title="Matcher", default=True),
    st.Page("compare_page.py", title="Compare Prompts"),
])
pg.run()
