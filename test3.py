import streamlit as st

with st.sidebar:
    st.header("SIDE BAR")

    summary_length = st.radio(
        "Summary Length:",
        options=["Brief (3 bullets)", "Standard (5 bullets)", "Detailed (7-8 bullets)"],
        index=1
        )
    st.divider()

    upload_file=st.file_uploader("Or upload a text file:", type=["txt"])
