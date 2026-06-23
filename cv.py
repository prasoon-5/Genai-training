
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# -----------------------
# CONFIG
# -----------------------

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

st.set_page_config(
    page_title="AI CV Builder",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI CV Builder")

# -----------------------
# SIDEBAR
# -----------------------

with st.sidebar:

    st.header("CV Settings")

    template = st.selectbox(
        "Template",
        [
            "Professional",
            "Modern",
            "Minimal",
            "Software Engineer",
            "Student/Fresher"
        ]
    )

    reference_cv = st.selectbox(
        "Reference Style",
        [
            "Software Engineer",
            "Data Analyst",
            "Project Manager",
            "UI/UX Designer",
            "Fresh Graduate"
        ]
    )

# -----------------------
# PERSONAL INFO
# -----------------------

st.header("Personal Information")

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("Full Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone")

with col2:
    linkedin = st.text_input("LinkedIn")
    github = st.text_input("GitHub")
    location = st.text_input("Location")

# -----------------------
# SUMMARY
# -----------------------

st.header("Professional Summary")

summary = st.text_area(
    "Summary",
    height=120
)

# -----------------------
# EDUCATION
# -----------------------

st.header("Education")

education = st.text_area(
    "Education",
    height=150,
    placeholder="""
Bachelor of Computer Engineering
ABC University
2022 - 2026
CGPA: 3.8
"""
)

# -----------------------
# EXPERIENCE
# -----------------------

st.header("Experience")

experience = st.text_area(
    "Experience",
    height=200,
    placeholder="""
Software Intern
XYZ Company
June 2025 - Aug 2025

- Built web applications
- Worked with APIs
"""
)

# -----------------------
# SKILLS
# -----------------------

st.header("Skills")

skills = st.text_area(
    "Skills",
    placeholder="Python, Django, SQL, Git, Docker"
)

# -----------------------
# PROJECTS
# -----------------------

st.header("Projects")

projects = st.text_area(
    "Projects",
    height=200
)

# -----------------------
# CERTIFICATIONS
# -----------------------

st.header("Certifications")

certifications = st.text_area(
    "Certifications",
    height=120
)

# -----------------------
# AI SUMMARY
# -----------------------

if st.button("✨ Generate AI Summary"):

    prompt = f"""
Create a professional ATS-friendly resume summary.

Reference Style:
{reference_cv}

Name:
{name}

Education:
{education}

Experience:
{experience}

Skills:
{skills}

Projects:
{projects}

Return only the summary.
"""

    with st.spinner("Generating Summary..."):

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        st.session_state["generated_summary"] = (
            response.choices[0].message.content
        )

if "generated_summary" in st.session_state:

    summary = st.text_area(
        "Generated Summary",
        value=st.session_state["generated_summary"],
        height=150
    )

# -----------------------
# ATS SCORE
# -----------------------

if st.button("📊 Calculate ATS Score"):

    score = 0

    if summary.strip():
        score += 20

    if education.strip():
        score += 20

    if experience.strip():
        score += 25

    if skills.strip():
        score += 20

    if projects.strip():
        score += 10

    if certifications.strip():
        score += 5

    st.success(f"ATS Score: {score}/100")

# -----------------------
# CV MARKDOWN
# -----------------------

markdown_cv = f"""
# {name}

**Location:** {location}

**Email:** {email}

**Phone:** {phone}

**LinkedIn:** {linkedin}

**GitHub:** {github}

---

## Professional Summary

{summary}

---

## Education

{education}

---

## Experience

{experience}

---

## Skills

{skills}

---

## Projects

{projects}

---

## Certifications

{certifications}
"""

# -----------------------
# PREVIEW
# -----------------------

st.header("CV Preview")

st.markdown(markdown_cv)

# -----------------------
# DOWNLOAD RAW MARKDOWN
# -----------------------

st.download_button(
    label="⬇ Download CV (.md)",
    data=markdown_cv,
    file_name=f"{name.replace(' ', '_')}_CV.md" if name else "resume.md",
    mime="text/markdown"
)

# -----------------------
# AI ATS MARKDOWN CV
# -----------------------

if st.button("🚀 Generate ATS Optimized CV"):

    prompt = f"""
Create a professional ATS-friendly resume in Markdown.

Template:
{template}

Reference Style:
{reference_cv}

Name: {name}
Location: {location}
Email: {email}
Phone: {phone}
LinkedIn: {linkedin}
GitHub: {github}

Summary:
{summary}

Education:
{education}

Experience:
{experience}

Skills:
{skills}

Projects:
{projects}

Certifications:
{certifications}

Requirements:
- Professional formatting
- ATS friendly
- Clean markdown
- Use bullet points where appropriate

Return ONLY markdown.
"""

    with st.spinner("Generating ATS Resume..."):

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        ats_cv = response.choices[0].message.content

        st.subheader("ATS Optimized Resume")

        st.markdown(ats_cv)

        st.download_button(
            "⬇ Download ATS Resume (.md)",
            ats_cv,
            file_name=f"{name.replace(' ', '_')}_ATS_CV.md" if name else "ATS_CV.md",
            mime="text/markdown"
        )

