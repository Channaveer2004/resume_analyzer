import streamlit as st
import fitz  # PyMuPDF
import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Initialize Groq Client
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Extract text from uploaded PDF
def extract_text_from_pdf(uploaded_file):
    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

# Ask Groq
def ask_groq(prompt, max_tokens=500):
    completion = groq_client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=max_tokens,
        temperature=0.4,
    )
    return completion.choices[0].message.content

# Streamlit UI
st.set_page_config(page_title="AI Resume Analyzer", layout="wide")
st.title("📄 AI Resume Analyzer")
st.markdown("Upload your resume to get insights, skill gaps, and a personalized improvement roadmap.")

uploaded_file = st.file_uploader("Upload your Resume (PDF)", type=["pdf"])

if uploaded_file:
    with st.spinner("📚 Extracting text from resume..."):
        resume_text = extract_text_from_pdf(uploaded_file)

    # ANALYSIS
    with st.spinner("✍️ Summarizing Resume..."):
        summary = ask_groq(
            f"Summarize this resume highlighting skills, education, and experience:\n\n{resume_text}",
            max_tokens=500
        )

    with st.spinner("🔎 Finding Skill Gaps..."):
        gaps = ask_groq(
            f"Analyze this resume and highlight missing skills, certifications, or experiences needed for better job opportunities:\n\n{resume_text}",
            max_tokens=400
        )

    with st.spinner("🚀 Creating Future Roadmap..."):
        roadmap = ask_groq(
            f"Based on this resume, suggest a future roadmap to improve career prospects (skills to learn, certifications needed, industry exposure):\n\n{resume_text}",
            max_tokens=400
        )

    # OUTPUT SECTIONS
    st.markdown("---")
    st.header("📑 Resume Summary")
    st.markdown(
        f"<div style='background-color: #000000; padding: 15px; border-radius: 10px; font-size:16px; color:white;'>{summary}</div>",
        unsafe_allow_html=True
    )

    st.markdown("---")
    st.header("🛠️ Skill Gaps & Missing Areas")
    st.markdown(
        f"<div style='background-color: #000000; padding: 15px; border-radius: 10px; font-size:16px; color:white;'>{gaps}</div>",
        unsafe_allow_html=True
    )

    st.markdown("---")
    st.header("🚀 Future Roadmap & Preparation Strategy")
    st.markdown(
        f"<div style='background-color: #000000; padding: 15px; border-radius: 10px; font-size:16px; color:white;'>{roadmap}</div>",
        unsafe_allow_html=True
    )

    st.success("✅ Resume Analysis Completed Successfully!")
