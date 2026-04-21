import streamlit as st
from analyzer import analyse_resume

st.set_page_config(page_title="AI Resume Analyser", page_icon="📄", layout="wide")
st.title("📄 AI Resume Analyser")
st.markdown("Paste your job description and resume below to get an ATS score and actionable feedback.")

col1, col2 = st.columns(2)

with col1:
    job_desc = st.text_area("🏢 Job Description", height=300, placeholder="Paste the full job description here...")

with col2:
    resume = st.text_area("📋 Your Resume", height=300, placeholder="Paste your resume text here...")

if st.button("🔍 Analyse Resume", type="primary", disabled=not (job_desc and resume)):
    with st.spinner("Analysing with Gemini AI..."):
        result = analyse_resume(job_desc, resume)

    # ATS Score
    score = result["ats_score"]
    color = "🟢" if score >= 70 else "🟡" if score >= 50 else "🔴"
    st.markdown(f"## {color} ATS Score: **{score}/100** — {result['overall_verdict']}")
    st.markdown(f"> {result['summary']}")
    st.divider()

    col3, col4 = st.columns(2)
    with col3:
        st.subheader("✅ Matched Keywords")
        for kw in result["matched_keywords"]:
            st.markdown(f"- `{kw}`")

        st.subheader("💪 Strengths")
        for s in result["strengths"]:
            st.success(s, icon="✅")

    with col4:
        st.subheader("❌ Missing Keywords")
        for kw in result["missing_keywords"]:
            st.markdown(f"- `{kw}`")

        st.subheader("🔧 Improvements")
        for item in result["improvements"]:
            with st.expander(f"⚠️ {item['issue']}"):
                st.info(item["suggestion"])