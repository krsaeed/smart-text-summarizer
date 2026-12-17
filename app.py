import streamlit as st
import time
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, Field
from typing import List, Optional


load_dotenv()

class Summarizer(BaseModel):
    summary: list[str] = Field(description="Key takeaways from the text, one point per item, without leading bullet symbols.")
    themes: list[str] = Field(description="Main topics or themes mentioned.")
    sentiment: str = Field(description="Overall sentiment: Positive, Negative, Neutral, or Mixed.")
    confidence_score: float = Field(description="Confidence score between 0.0 and 1.0.")

client = genai.Client()

st.set_page_config(page_title="Smart Text Summarizer", page_icon="📝", layout="centered")

# --- SIDEBAR CONTROLS ---
with st.sidebar:
    st.header("⚙️ Settings & Upload")

    # 1. Summary length selector
    summary_length = st.radio(
        "Summary Length:",
        options=["Brief (3 bullets)", "Standard (5 bullets)", "Detailed (7-8 bullets)"],
        index=1
    )

    st.divider()

    # 2. Optional .txt file uploader
    uploaded_file = st.file_uploader("Or upload a .txt file:", type=["txt"])

# --- MAIN PAGE ---
st.title("Smart Text Summarizer")
st.write("Welcome to my first streamlit dashboard")

# If a file was uploaded, read its text; otherwise use the text area
default_text = ""
if uploaded_file is not None:
    default_text = uploaded_file.read().decode("utf-8")

user_text=st.text_area("Input text:", value=default_text, height=200)


if st.button("Analyze Text", type="primary"):
    if user_text.strip()=="":
        st.warning("Please enter some text first or upload a .txt file")
    else:
        prompt = (
                f"Analyze and summarize this text."
                f"Provide a {summary_length} summary.\n\n  of {user_text}")
        with st.spinner("Analysing..."):
            try:
                interaction = client.interactions.create(
                    model="gemini-4-hydrogen",
                    input=f"Analyze and summarize this text:\n\n{user_text}",
                    response_format={
                        "type": "text",
                        "mime_type": "application/json",
                        "schema": Summarizer.model_json_schema()
                    },
                )
            except Exception:
                # Fallback if gemini-4-hydrogen is overloaded
                st.toast("High demand on gemini-4-hydrogen, switching to fallback model...")
                interaction = client.interactions.create(
                    model="gemini-2.5-flash",
                    input=f"Analyze and summarize this text:\n\n{user_text}",
                    response_format={
                        "type": "text",
                        "mime_type": "application/json",
                        "schema": Summarizer.model_json_schema()
                    },
                )
            result = Summarizer.model_validate_json(interaction.output_text)

        #summary = [
         #   "AI helps machines learn and make decisions.",
          #  "It improves healthcare and farming.",
           # "Responsible use leads to innovation."
        #]
        #themes = ["Technology", "Healthcare", "Productivity"]
        #sentiment = "Positive"
        #confidence_score = 0.92

        st.divider() 

        st.metric(label="Overall Sentiment", value=result.sentiment, delta=f"{result.confidence_score:.0%} Confidence")

        st.subheader("Core Themes")
        columns = st.columns(len(result.themes))
        for col, theme in zip(columns, result.themes):
            col.info(theme)

        st.subheader("Key Takeaways")
        for point in result.summary:
            st.markdown(f"- {point}")

         # --- EXPORT FEATURE ---
        st.divider()
        bullet_text = "\n".join([f"- {point}" for point in result.summary])
        report_markdown = (
            f"# Text Analysis Report\n\n"
            f"**Sentiment:** {result.sentiment} ({result.confidence_score:.0%} confidence)\n"
            f"**Core Themes:** {', '.join(result.themes)}\n\n"
            f"## Key Takeaways\n{bullet_text}\n"
        )

        st.download_button(
            label="📥 Download Report (.md)",
            data=report_markdown,
            file_name="summary_report.md",
            mime="text/markdown"
        )



