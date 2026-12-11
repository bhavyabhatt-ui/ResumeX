
import streamlit as st
from pypdf import PdfReader
import re

st.set_page_config(
    page_title="ResumeX AI Analyzer",
    page_icon="📄",
    layout="centered"
)

SKILLS = [
    "python", "java", "c++", "flutter", "dart",
    "sql", "mysql", "firebase", "html", "css",
    "javascript", "react", "node.js", "machine learning",
    "deep learning", "data analysis", "pandas",
    "numpy", "scikit-learn", "tensorflow",
    "communication", "teamwork", "git", "github",
    "excel", "power bi", "android", "django",
    "flask", "fastapi", "rest api"
]


def extract_text(pdf_file):
    reader = PdfReader(pdf_file)
    pages = []

    for page in reader.pages:
        pages.append(page.extract_text() or "")

    return "\n".join(pages)


def find_skills(text):
    text = text.lower()
    found = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"
        if re.search(pattern, text):
            found.append(skill)

    return sorted(found)


st.title("📄 ResumeX")
st.subheader("AI Resume Analyzer")
st.write(
    "Upload your resume and compare your skills "
    "with your target job description."
)

uploaded_file = st.file_uploader(
    "Upload your resume (PDF)",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste the job description",
    height=180,
    placeholder="Paste the required skills and job details here..."
)

if st.button("Analyze Resume", type="primary"):

    if uploaded_file is None:
        st.warning("Please upload your resume first.")

    elif not job_description.strip():
        st.warning("Please enter the job description.")

    else:
        try:
            resume_text = extract_text(uploaded_file)

            if not resume_text.strip():
                st.error(
                    "No readable text found. Try a text-based PDF resume."
                )
            else:
                resume_skills = find_skills(resume_text)
                required_skills = find_skills(job_description)

                matched = [
                    skill for skill in required_skills
                    if skill in resume_skills
                ]

                missing = [
                    skill for skill in required_skills
                    if skill not in resume_skills
                ]

                score = (
                    round(len(matched) / len(required_skills) * 100)
                    if required_skills else 0
                )

                st.divider()
                st.header("Analysis Results")

                col1, col2 = st.columns(2)

                col1.metric("Skill Match Score", f"{score}%")
                col2.metric("Matched Skills", len(matched))

                st.progress(score / 100)

                st.subheader("✅ Skills Found in Resume")
                if resume_skills:
                    st.write(", ".join(resume_skills))
                else:
                    st.info("No skills from the built-in list were found.")

                st.subheader("🎯 Matching Skills")
                if matched:
                    st.success(", ".join(matched))
                else:
                    st.write("No matching skills found.")

                st.subheader("📌 Missing Skills")
                if missing:
                    st.warning(", ".join(missing))
                else:
                    st.success("All detected job skills are matched!")

                st.subheader("💡 Suggestions")
                if missing:
                    st.write(
                        "If you genuinely have these skills, add them "
                        "clearly to your resume with relevant project "
                        "or work examples."
                    )
                else:
                    st.write(
                        "Highlight your projects, experience, and "
                        "achievements relevant to the job."
                    )

                st.caption(
                    "Note: This score measures keyword overlap only. "
                    "It is not an official ATS score or a hiring prediction."
                )

        except Exception as error:
            st.error(f"Could not analyze the PDF: {error}")
