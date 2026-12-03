
import streamlit as st

from analyzer import (
    extract_resume_text,
    extract_skills,
    compare_skills
)

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #f5f3ff, #eff6ff);
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

.hero {
    background: linear-gradient(120deg, #4f46e5, #7c3aed);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 30px;
}

.hero h1 {
    color: white;
    font-size: 38px;
    font-weight: 800;
}

.hero p {
    color: #ede9fe;
    font-size: 17px;
}

.section {
    background: white;
    padding: 24px;
    border-radius: 15px;
    border: 1px solid #e5e7eb;
    margin-bottom: 20px;
}

.section-title {
    color: #312e81;
    font-size: 21px;
    font-weight: 700;
    margin-bottom: 15px;
}

div.stButton > button {
    background: linear-gradient(90deg, #4f46e5, #7c3aed);
    color: white;
    border: none;
    border-radius: 10px;
    height: 48px;
    font-size: 16px;
    font-weight: bold;
    width: 100%;
}

div.stButton > button:hover {
    background: #4338ca;
    color: white;
}

.skill-box {
    background: #f5f3ff;
    padding: 15px;
    border-radius: 10px;
    margin-bottom: 10px;
    color: #3730a3;
    line-height: 2;
}

.success-box {
    background: #ecfdf5;
    padding: 18px;
    border-radius: 12px;
    border-left: 5px solid #10b981;
}

.missing-box {
    background: #fff1f2;
    padding: 18px;
    border-radius: 12px;
    border-left: 5px solid #f43f5e;
}

.footer {
    text-align: center;
    color: #64748b;
    padding: 25px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>📄 AI Resume Analyzer</h1>
    <p>Analyze your resume, identify skill gaps, and improve
    your chances of getting your dream job.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- INPUT SECTION ----------------

col1, col2 = st.columns(2, gap="large")

with col1:

    st.markdown('<div class="section">', unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">📁 Upload Your Resume</div>',
        unsafe_allow_html=True
    )

    uploaded_file = st.file_uploader(
        "Choose your resume (PDF)",
        type=["pdf"]
    )

    if uploaded_file:
        st.success(f"Uploaded: {uploaded_file.name}")

    st.markdown('</div>', unsafe_allow_html=True)


with col2:

    st.markdown('<div class="section">', unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">💼 Job Description</div>',
        unsafe_allow_html=True
    )

    job_description = st.text_area(
        "Paste the job requirements",
        height=180,
        placeholder="Example: Java, Spring Boot, SQL, React..."
    )

    st.markdown('</div>', unsafe_allow_html=True)


# ---------------- ANALYZE BUTTON ----------------

st.write("")

if st.button("🚀 Analyze My Resume", type="primary"):

    if uploaded_file is None:
        st.error("Please upload your resume first.")

    elif not job_description.strip():
        st.error("Please enter the job description.")

    else:

        try:

            with st.spinner("Analyzing your resume..."):

                resume_text = extract_resume_text(uploaded_file)

                if not resume_text.strip():
                    st.error(
                        "No text found. Please upload a text-based PDF."
                    )
                    st.stop()

                resume_skills = extract_skills(resume_text)

                job_skills = extract_skills(job_description)

                result = compare_skills(
                    resume_skills,
                    job_skills
                )

            # ---------------- RESULTS ----------------

            st.markdown("---")

            st.header("📊 Resume Analysis Dashboard")

            # Match percentage

            match = result["match_percentage"]

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "🎯 Resume Match",
                    f"{match}%"
                )

            with col2:
                st.metric(
                    "✅ Matched Skills",
                    len(result["matched_skills"])
                )

            with col3:
                st.metric(
                    "❌ Missing Skills",
                    len(result["missing_skills"])
                )

            # Progress bar

            st.write("### Overall Skill Match")

            st.progress(
                max(0.0, min(1.0, float(match) / 100))
            )

            # Matched and missing skills

            st.write("### Skill Comparison")

            col1, col2 = st.columns(2, gap="large")

            with col1:

                st.markdown(
                    '<div class="success-box">'
                    '<h4>✅ Matched Skills</h4>'
                    '</div>',
                    unsafe_allow_html=True
                )

                if result["matched_skills"]:
                    for skill in result["matched_skills"]:
                        st.success(skill)
                else:
                    st.info("No matching skills found.")

            with col2:

                st.markdown(
                    '<div class="missing-box">'
                    '<h4>❌ Missing Skills</h4>'
                    '</div>',
                    unsafe_allow_html=True
                )

                if result["missing_skills"]:
                    for skill in result["missing_skills"]:
                        st.error(skill)
                else:
                    st.success("No missing skills!")

            # All skills

            st.write("### 📝 Complete Skills Overview")

            with st.expander("View Resume Skills"):
                st.write(
                    ", ".join(resume_skills)
                    if resume_skills else "No skills detected"
                )

            with st.expander("View Required Job Skills"):
                st.write(
                    ", ".join(job_skills)
                    if job_skills else "No skills detected"
                )

        except Exception as e:
            st.error(f"Error analyzing resume: {e}")


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
   <p>
    © 2026 AI Resume Analyzer. All Rights Reserved.
    <br>
    Made with 💜 by Pratiksha
</p>
</div>
""", unsafe_allow_html=True)
