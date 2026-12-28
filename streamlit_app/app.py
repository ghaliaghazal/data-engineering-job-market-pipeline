import streamlit as st

st.set_page_config(
    page_title="Data Engineer Job Market",
    page_icon="📊",
    layout="wide")

pages = [
    st.Page("home.py", title="Home", default=True),
    st.Page("pages/1_Job_Market_Analysis.py", title="Job Market Analysis"),
    st.Page("pages/2_Skills_Analysis.py", title="Skills Analysis"),
    st.Page("chatbot_page.py", title="AI Chatbot"),
]

navigation = st.navigation(pages)
navigation.run()