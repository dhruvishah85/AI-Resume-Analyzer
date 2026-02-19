import streamlit as st
import pdfplumber
import re
from utils import query_model
from prompt import (build_prompt, build_resume_review_prompt, build_rewrite_prompt,build_interview_prompt)

import streamlit as st
import re

# ===============================
# PAGE CONFIG
# ===============================
st.set_page_config(
    page_title="AI Resume Intelligence Suite",
    page_icon="🚀",
    layout="wide"
)

# ===============================
# DARK STARTUP STYLING
# ===============================
st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
}
.big-title {
    font-size: 42px;
    font-weight: 700;
}
.subtitle {
    font-size: 18px;
    color: #9aa0a6;
}
.section-title {
    font-size: 20px;
    font-weight: 600;
    margin-bottom: 10px;
}
.result-box {
    padding: 20px;
    border-radius: 12px;
    background-color: #161B22;
}
</style>
""", unsafe_allow_html=True)

# ===============================
# HELPER FUNCTIONS
# ===============================
def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text()
    return text

def extract_score(text):
    match = re.search(r'(\d{1,3})\%', text)
    if match:
        return int(match.group(1))
    return None


# 🔴 Replace this with your real model call
# def query_model(prompt):
#     # connect to your LLaMA / HuggingFace here
#     return "ATS Match Score: 76%\n\nSample AI generated response based on selected mode."


# ===============================
# SIDEBAR – CONTROL PANEL
# ===============================

with st.sidebar:
    st.title("⚙️ AI Control Panel")

    mode = st.radio(
        "Select AI Mode",
        [
            "Resume Review (With Job Description)",
            "Resume Review (Without Job Description)",
            "Resume Rewrite",
            "Interview Questions"
        ]
    )

    st.markdown("---")

    st.subheader("📘 How to Use")
    st.info(
        "1️⃣ Upload your resume\n\n"
        "2️⃣ Add job details (optional depending on mode)\n\n"
        "3️⃣ Select AI mode\n\n"
        "4️⃣ Click Run AI\n\n"
        "5️⃣ Review insights & optimize"
    )

    run_ai = st.button("🚀 Run AI")

# ===============================
# MAIN HEADER
# ===============================

st.markdown('<div class="big-title">🚀 AI Resume Analyzer</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Optimize your resume with AI-powered analysis and feedback</div>', unsafe_allow_html=True)
st.markdown("---")

# ===============================
# MAIN CONTENT LAYOUT
# ===============================

col1, col2 = st.columns(2)

# -------------------------------
# LEFT: Upload Resume
# -------------------------------
with col1:
    st.markdown('<div class="section-title">📄 Upload Your Resume</div>', unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"]
    )

    if uploaded_file:
        st.success("Resume uploaded successfully!")

        resume_text = extract_text_from_pdf(uploaded_file)
        st.session_state.resume_text = resume_text

        with st.expander("Preview Extracted Text"):
            st.write(resume_text)

# -------------------------------
# RIGHT: Job Details
# -------------------------------
with col2:
    st.markdown('<div class="section-title">📝 Job Details</div>', unsafe_allow_html=True)

    job_title = st.text_input("Job Title")

    job_description = st.text_area(
        "Job Description",
        height=220
    )

# ===============================
# AI EXECUTION
# ===============================

if run_ai:

    if "resume_text" not in st.session_state:
        st.error("Please upload your resume first.")
    else:

        resume_text = st.session_state.resume_text

        if mode == "Resume Review (With Job Description)":
            prompt = build_prompt(resume_text, job_description)

        elif mode == "Resume Review (Without Job Description)":
            prompt = build_resume_review_prompt(resume_text)

        elif mode == "Resume Rewrite":
            prompt = build_rewrite_prompt(resume_text, job_description)

        elif mode == "Interview Questions":
            prompt = build_interview_prompt(resume_text, job_description)

        with st.spinner("Running AI analysis..."):
            result = query_model(prompt)

        st.session_state.ai_result = result
        st.session_state.active_mode = mode


# ===============================
# DISPLAY RESULTS
# ===============================

if "ai_result" in st.session_state:

    st.markdown("---")

    st.subheader(f"📊 {st.session_state.active_mode} Result")

    result_text = st.session_state.ai_result

    # Show score only for review modes
    if "Review" in st.session_state.active_mode:

        score = extract_score(result_text)

        if score:
            col1, col2 = st.columns([1, 3])

            with col1:
                st.metric("ATS Match Score", f"{score}%")
                st.progress(score / 100)

            with col2:
                st.markdown('<div class="result-box">', unsafe_allow_html=True)
                st.write(result_text)
                st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.markdown(
    f"""
    <div class="result-box">
        {result_text}
    </div>
    """,
    unsafe_allow_html=True
)


    else:
        st.markdown(
    f"""
    <div class="result-box">
        {result_text}
    </div>
    """,
    unsafe_allow_html=True
)


# st.set_page_config(page_title="AI Resume Analyzer", page_icon="📊", layout="wide")

# # ------------------ Header ------------------
# st.title("📊 AI Resume Intelligence Suite")
# st.caption("ATS Matching • Resume Rewriting • Interview Preparation")
# st.markdown("---")

# # ------------------ Mode ------------------
# mode = st.radio(
#     "Select Mode",
#     ["🎯 ATS Match", "📝 Resume Review"],
#     horizontal=True
# )

# col1, col2 = st.columns(2)

# with col1:
#     uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

# with col2:
#     job_description = st.text_area(
#         "Paste Job Description",
#         height=250,
#         disabled=(mode == "📝 Resume Review")
#     )

# # ------------------ Extract PDF ------------------
# def extract_text_from_pdf(file):
#     text = ""
#     with pdfplumber.open(file) as pdf:
#         for page in pdf.pages:
#             if page.extract_text():
#                 text += page.extract_text()
#     return text

# # ------------------ Extract Score ------------------
# def extract_score(text):
#     match = re.search(r'(\d+)%', text)
#     if match:
#         return int(match.group(1))
#     return None    

# # ------------------ Buttons ------------------
# analyze = st.button("🚀 Analyze Resume")

# if analyze:

#     if not uploaded_file:
#         st.warning("Please upload resume.")
#         st.stop()

#     resume_text = extract_text_from_pdf(uploaded_file)
#     st.session_state.resume_text = resume_text

#     if mode == "🎯 ATS Match":
#         if not job_description.strip():
#             st.warning("Please provide job description.")
#             st.stop()
#         with st.spinner("Analyzing..."):
#             result = build_prompt(resume_text, job_description)
#     else:
#         with st.spinner("Analyzing..."):
#             result = build_resume_review_prompt(resume_text)

#     st.success("Analysis Complete")

#     score = extract_score(result)

#     if score:
#         st.metric(
#             label="ATS Match Score",
#             value=f"{score}%",
#         )

#         st.progress(score / 100)

#     # with st.expander("📋 Detailed Analysis", expanded=True):
#         st.write(result)

#     st.markdown("---")
#     st.subheader("✨ Smart Actions")

#     colA, colB = st.columns(2)

#     # Resume Rewrite
#     with colA:
#         if st.button("🔄 Rewrite Resume"):
#             rewrite_prompt = build_rewrite_prompt(resume_text, job_description)
#             with st.spinner("Rewriting Resume..."):
#                 rewritten = query_model("You are an expert.",rewrite_prompt)
#                 st.rerun()
#             st.subheader("✍️ Rewritten Resume")
#             st.write(rewritten)

#     # Interview Questions
#     with colB:
#         if st.button("🎤 Generate Interview Questions"):
#             interview_prompt = build_interview_prompt(resume_text, job_description)
#             with st.spinner("Generating Questions..."):
#                 questions = query_model(interview_prompt)
#             st.subheader("📌 Interview Questions")
#             st.write(questions)
