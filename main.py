import streamlit as st
import PyPDF2
import io
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="centered")
st.title("📄 AI Resume Analyzer")
st.markdown("Upload your resume and get AI-powered feedback tailored to your target job.")

def extract_text_from_pdf(uploaded_file):
    pdf_reader = PyPDF2.PdfReader(uploaded_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

def analyze_resume(resume_text, job_description):
    prompt = f"""
You are an expert HR consultant and resume coach. Analyze the resume below against the job description provided.

Give the following:
1. **Match Score** (out of 100) with a brief reason
2. **Strengths** - What the candidate does well for this role
3. **Missing Skills / Gaps** - Key skills or experience missing
4. **Suggestions** - Specific improvements to the resume
5. **Overall Verdict** - Should they apply? Yes / Maybe / No with reason

Resume:
{resume_text}

Job Description:
{job_description}
"""
    response = client.chat.completions.create(
       model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

col1, col2 = st.columns(2)

with col1:
    st.subheader("📎 Upload Resume")
    uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])

with col2:
    st.subheader("💼 Job Description")
    job_description = st.text_area("Paste the job description here", height=200)

st.divider()

if st.button("🔍 Analyze Resume", use_container_width=True):
    if not uploaded_file:
        st.warning("Please upload a resume PDF.")
    elif not job_description.strip():
        st.warning("Please enter a job description.")
    else:
        with st.spinner("Analyzing your resume with Groq AI..."):
            resume_text = extract_text_from_pdf(uploaded_file)
            result = analyze_resume(resume_text, job_description)

        st.success("Analysis Complete!")
        st.markdown("## 📊 Analysis Result")
        st.markdown(result)
