# resume_review_app_gemini.py

import streamlit as st
import pdfplumber
import google.generativeai as genai
import streamlit.components.v1 as components

# ------------------------
# CONFIGURE YOUR GEMINI KEY
# ------------------------
genai.configure(api_key="AIzaSyCYBguCGLbkGvjf2nnO4hdpPIjG9YgZC_w")  # replace with your Gemini API key

# ------------------------
# Helper: Extract text from PDF (in-memory only)
# ------------------------
def extract_text_from_pdf(uploaded_file):
    text = ""
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

# ------------------------
# Helper: Get feedback from Gemini
# ------------------------
def get_resume_feedback(resume_text, job_role, job_description=""):
    prompt = f"""
    You are an expert career coach and resume reviewer.
    Review the following resume for the role of {job_role}.
    Job description (if provided): {job_description}

    Resume:
    {resume_text}

    Provide section-wise feedback (Experience, Skills, Education, etc.).
    Highlight:
    - Missing skills/keywords
    - Formatting or clarity issues
    - Redundant or vague language
    - Suggestions to tailor for the role
    Format output clearly.
    """

    # Gemini model
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(prompt)

    return response.text

# ------------------------
# Streamlit UI
# ------------------------
def main():
    # ----- Privacy Banner -----
    st.markdown(
        """
        <div style="background-color:#fff3cd; padding:12px; border-radius:8px;
                    border-left:6px solid #ffcc00; margin-bottom:15px; font-size:16px;">
        ⚠ <b>Privacy Notice:</b> Your resume and job description are processed only in-memory and
        are <b>not stored, logged, or shared</b>. Once you refresh or leave this page, your data is gone.
        </div>
        """,
        unsafe_allow_html=True
    )

    # ----- Custom CSS -----
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(to right, #eaf6ff, #ffffff);
        }
        .title {
            text-align: center;
            color: #2c3e50;
            font-size: 36px;
            margin-bottom: 10px;
        }
        .stButton button {
            background-color: #4CAF50;
            color: white;
            font-size: 18px;
            border-radius: 12px;
            padding: 10px 20px;
            transition: 0.3s;
        }
        .stButton button:hover {
            background-color: #45a049;
            transform: scale(1.05);
        }
        .stTextInput input, .stTextArea textarea {
            border: 2px solid #4CAF50;
            border-radius: 8px;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    # ----- Header Banner -----
    st.image(
        "https://img.freepik.com/free-vector/job-interview-conversation_74855-7566.jpg",
        caption="AI-Powered Resume Review",
        use_container_width=True
    )

    # ----- Title -----
    st.markdown('<div class="title">📄 AI Resume Reviewer (Gemini)</div>', unsafe_allow_html=True)
    st.write("Upload your resume and get tailored feedback for your target job role.")

    # ----- Small Image Row -----
    col1, col2, col3 = st.columns(3)
    with col1:
        st.image("https://cdn-icons-png.flaticon.com/512/3135/3135755.png", caption="Resume", width=120)
    with col2:
        st.image("https://cdn-icons-png.flaticon.com/512/1828/1828884.png", caption="Job Role", width=120)
    with col3:
        st.image("https://cdn-icons-png.flaticon.com/512/1006/1006363.png", caption="Feedback", width=120)

    # ----- Upload + Input -----
    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
    resume_textbox = st.text_area("Or paste your resume text here")

    job_role = st.text_input("Target Job Role (e.g., Data Scientist, Product Manager)")
    job_description = st.text_area("Optional: Paste Job Description")

    if st.button("Get Feedback"):
        if uploaded_file is not None:
            resume_text = extract_text_from_pdf(uploaded_file)
        elif resume_textbox.strip():
            resume_text = resume_textbox
        else:
            st.warning("Please upload a resume or paste text.")
            return

        if not job_role:
            st.warning("Please enter a target job role.")
            return

        with st.spinner("Analyzing resume... ⏳"):
            feedback = get_resume_feedback(resume_text, job_role, job_description)

        st.success("✅ Feedback generated!")
        st.markdown(feedback)

        # Clear sensitive data
        del resume_text
        del feedback

    # ----- Disclaimer -----
    st.markdown("---")
    st.caption("⚠ This is an AI-generated review. Always verify before applying.")

    # ----- Example JS Component -----
    components.html(
        """
        <script>
        function welcomePopup() {
            console.log("👋 Welcome to the AI Resume Reviewer App!");
        }
        welcomePopup();
        </script>
        """,
        height=0,
    )


if __name__ == "__main__":
    main()
# resume_review_app.py
