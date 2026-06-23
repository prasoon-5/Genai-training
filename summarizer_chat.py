import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

st.set_page_config(
    page_title="AI Text Summarizer",
    page_icon="📝",
    layout="wide"
)

st.title("📝 AI Text Summarizer")

text = st.text_area(
    "Enter text",
    height=300
)

summary_type = st.selectbox(
    "Summary Type",
    [
        "Short",
        "Medium",
        "Detailed",
        "Bullet Points",
        "Key Takeaways",
        "ELI5 (Simple)",
        "Academic",
        "Executive",
        "One Sentence"
    ]
)

if st.button("Generate Summary"):

    if not text.strip():
        st.warning("Please enter some text.")
        st.stop()

    prompt = f"""
Summarize the following text.

Text:
{text}

Summary Style: {summary_type}

Instructions:
- Short: 3-5 lines
- Medium: One paragraph
- Detailed: Detailed explanation with important points
- Bullet Points: Return concise bullet points
- Key Takeaways: Return only the most important insights
- ELI5 (Simple): Explain as if teaching a beginner
- Academic: Formal academic summary
- Executive: Business-oriented executive summary
- One Sentence: Summarize in exactly one sentence

Return only the summary.
"""

    with st.spinner("Generating summary..."):

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        st.subheader("Summary")
        st.write(response.choices[0].message.content)