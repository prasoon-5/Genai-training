import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os
from pypdf import PdfReader

# Load environment variables
load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

st.set_page_config(
    page_title="PDF Question Answering",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI PDF Question Answering System")

# Store PDF text
if "pdf_text" not in st.session_state:
    st.session_state.pdf_text = ""

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

# Extract PDF text
if uploaded_file:

    if st.button("Process PDF"):

        with st.spinner("Reading PDF..."):

            reader = PdfReader(uploaded_file)

            text = ""

            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

            st.session_state.pdf_text = text

        st.success("PDF processed successfully!")

# Question section
if st.session_state.pdf_text:

    question = st.text_input(
        "Ask a question from your PDF"
    )

    if st.button("Ask"):

        if not question.strip():
            st.warning("Please enter a question")
            st.stop()

        prompt = f"""
You are a document question answering assistant.

Answer the user's question ONLY from the provided PDF content.

If the answer is not present in the document, say:

"I could not find this information in the PDF."

PDF CONTENT:
{st.session_state.pdf_text}

QUESTION:
{question}

Answer:
"""

        with st.spinner("Thinking..."):

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

        st.subheader("Answer")
        st.write(response.choices[0].message.content)