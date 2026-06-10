import streamlit as st
import fitz  # PyMuPDF
import re

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄")

st.title("📄 AI Resume Analyzer (Final AI Version)")
st.write("Upload your resume and get AI-powered insights 🚀")

# =========================
# PDF TEXT EXTRACTION (BEST METHOD)
# =========================
def extract_text(uploaded_file):
    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

# =========================
# FILE UPLOAD
# =========================
uploaded_file = st.file_uploader("Upload Your Resume (PDF)", type=["pdf"])

if uploaded_file:

    text = extract_text(uploaded_file)
    resume_text = text.lower()

    st.success("✅ Resume Processed Successfully")

    # =========================
    # RAW TEXT
    # =========================
    st.subheader("📄 Extracted Text")
    st.text_area("", text, height=250)

    # =========================
    # BASIC STATISTICS
    # =========================
    st.subheader("📊 Resume Insights")

    words = len(text.split())
    st.write(f"📌 Total Words: {words}")

    # =========================
    # SKILL DETECTION (SMART)
    # =========================
    skills_db = [
        "python","sql","aws","docker","git","linux",
        "ec2","lambda","cloudformation","cloudfront",
        "dynamodb","cognito","bash","c","kubernetes"
    ]

    found_skills = []

    for skill in skills_db:
        if re.search(rf"\b{skill}\b", resume_text):
            found_skills.append(skill.upper())

    st.subheader("💡 Skills Found")

    if found_skills:
        st.write(", ".join(found_skills))
    else:
        st.write("No strong technical skills detected.")

    # =========================
    # ATS SCORING (IMPROVED AI LOGIC)
    # =========================
    score = 0

    # Skills weight
    score += min(len(found_skills) * 6, 60)

    # Resume length
    if words > 300:
        score += 20

    # Projects
    if "project" in resume_text:
        score += 10

    # Certifications
    if "certificat" in resume_text:
        score += 10

    score = min(score, 100)

    st.subheader("🎯 ATS Score")
    st.progress(score)
    st.write(f"ATS Score: {score}/100")

    # =========================
    # AI JOB ROLE PREDICTION
    # =========================
    st.subheader("🤖 AI Job Role Prediction")

    roles = []

    if "aws" in resume_text:
        roles.append("AWS Cloud Engineer")

    if "lambda" in resume_text or "serverless" in resume_text:
        roles.append("Serverless Cloud Engineer")

    if "docker" in resume_text and "kubernetes" in resume_text:
        roles.append("DevOps Engineer")

    if "python" in resume_text and "sql" in resume_text:
        roles.append("Backend Developer")

    if not roles:
        roles.append("IT Support / Cloud Trainee")

    for r in roles:
        st.success(r)

    # =========================
    # STRENGTHS ANALYSIS
    # =========================
    st.subheader("🤖 AI Resume Analysis")

    strengths = []

    if "aws" in resume_text:
        strengths.append("Strong AWS Cloud Knowledge")

    if "python" in resume_text:
        strengths.append("Good Python Programming Skills")

    if "docker" in resume_text:
        strengths.append("Containerization Experience")

    if "linux" in resume_text:
        strengths.append("Linux Knowledge")

    if strengths:
        st.write("### ✅ Strengths")
        for s in strengths:
            st.write(f"- {s}")

    # =========================
    # IMPROVEMENT SUGGESTIONS
    # =========================
    st.subheader("📈 Suggestions to Improve")

    suggestions = []

    if "kubernetes" not in resume_text:
        suggestions.append("Learn Kubernetes for DevOps roles")

    if "github" not in resume_text:
        suggestions.append("Add GitHub profile with projects")

    if "ci/cd" not in resume_text:
        suggestions.append("Learn CI/CD tools like Jenkins or GitHub Actions")

    if words < 300:
        suggestions.append("Add more project descriptions and experience details")

    for s in suggestions:
        st.write(f"⚠️ {s}")

    # =========================
    # FINAL SCORE SUMMARY
    # =========================
    st.subheader("📌 Final Summary")

    if score >= 80:
        st.success("Excellent Resume 🚀 Ready for interviews")
    elif score >= 60:
        st.warning("Good Resume 👍 Needs minor improvements")
    else:
        st.error("Needs Major Improvement ❗")