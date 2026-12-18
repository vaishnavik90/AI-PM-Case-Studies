
import streamlit as st
from pypdf import PdfReader
from html import escape
from google import genai
from datetime import datetime

st.set_page_config(
    page_title="StudyMate AI",
    layout="centered"
)

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

# Design based on the original Figma screens
st.markdown("""
<style>
.stApp {
    background-color: #FFFFFF;
    color: #111111;
}

.block-container {
    max-width: 440px;
    padding-top: 60px;
    padding-bottom: 40px;
}

h1, h2, h3, p, label {
    color: #111111 !important;
}

.stButton > button {
    background-color: #333333;
    color: white !important;
    border: none;
    border-radius: 0px;
    min-height: 44px;
    font-weight: 600;
}

.stButton > button p {
    color: white !important;
}

.stButton > button:hover {
    background-color: #555555;
    color: white !important;
}

.stTextArea textarea {
    background-color: #E4E4E4;
    color: #111111;
    border-radius: 0px;
}

[data-testid="stFileUploaderDropzone"] {
    background-color: #E4E4E4;
    border: 1px dashed #888888;
    border-radius: 0px;
}

.grey-box {
    background-color: #E4E4E4;
    color: #111111;
    padding: 20px;
    margin: 15px 0;
    white-space: pre-wrap;
}

.dashed-box {
    background-color: #E4E4E4;
    color: #111111;
    border: 1px dashed #777777;
    padding: 16px;
    margin: 15px 0;
}

.subtitle {
    color: #777777 !important;
    font-size: 15px;
}

header[data-testid="stHeader"] {
    background-color: #FFFFFF;
}
/* Fix question and result text visibility */
[data-testid="stMarkdownContainer"] {
    color: #111111;
}

[data-testid="stMarkdownContainer"] strong {
    color: #111111 !important;
}

/* Fix file upload area */
[data-testid="stFileUploaderDropzone"] {
    color: #333333 !important;
}

[data-testid="stFileUploaderDropzone"] span,
[data-testid="stFileUploaderDropzone"] small,
[data-testid="stFileUploaderDropzone"] p {
    color: #333333 !important;
}

/* Fix upload button */
[data-testid="stFileUploaderDropzone"] button {
    background-color: #333333 !important;
    color: #FFFFFF !important;
    border: none !important;
}

[data-testid="stFileUploaderDropzone"] button * {
    color: #FFFFFF !important;
}

/* Fix uploaded file visibility */
[data-testid="stFileUploaderFile"] {
    background-color: #E4E4E4 !important;
    color: #111111 !important;
}

[data-testid="stFileUploaderFile"] * {
    color: #111111 !important;
}

/* Fix feedback and success messages */
[data-testid="stAlert"],
[data-testid="stAlert"] [data-baseweb="notification"] {
    background-color: #E8F5E9 !important;
    color: #216E39 !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #216E39 !important;
}
/* Modern StudyMate AI design */

.stApp {
    background: #F5F8FF;
    color: #172B4D;
}

.block-container {
    max-width: 650px;
    padding-top: 55px;
    padding-bottom: 45px;
}

h1, h2, h3 {
    color: #172B4D !important;
    font-weight: 700;
    letter-spacing: -0.5px;
}

.subtitle {
    color: #64748B !important;
    font-size: 16px;
}

.stButton > button {
    background-color: #315CCB !important;
    color: #FFFFFF !important;
    border: none;
    border-radius: 12px;
    min-height: 48px;
    font-weight: 600;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background-color: #2348A8 !important;
    box-shadow: 0 4px 12px #315CCB30;
}

.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #172B4D !important;
    border: 1px solid #CBD5E1;
    border-radius: 12px;
    padding: 14px;
}

[data-testid="stFileUploaderDropzone"] {
    background-color: #EAF0FF !important;
    border: 1px dashed #7895DB;
    border-radius: 12px;
    padding: 18px;
}

.grey-box {
    background-color: #FFFFFF;
    color: #172B4D;
    border: 1px solid #DCE5F5;
    border-radius: 14px;
    padding: 24px;
    box-shadow: 0 4px 15px #172B4D08;
}

.dashed-box {
    background-color: #EAF0FF;
    color: #172B4D;
    border: 1px solid #CBD9F5;
    border-radius: 14px;
    padding: 20px;
}

header[data-testid="stHeader"] {
    background-color: #F5F8FF;
}
.stTextArea textarea::placeholder {
    color: #64748B !important;
    opacity: 1 !important;
}
</style>
""", unsafe_allow_html=True)

# Initialize application state
defaults = {
    "page": "Home",
    "question": "",
    "study_material": "",
    "file_name": "",
    "explanation": "",
    "summary": "",
    "feedback": "",
    "upload_key": 0
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# Navigation function
def go_to(page):
    st.session_state.page = page
    st.rerun()



# Real AI generation using Gemini
def generate_answer():
    question = st.session_state.question
    study_material = st.session_state.study_material

    prompt = f"""
You are StudyMate AI, a helpful study assistant for students.

Student question:
{question}

Study material:
{study_material}

Instructions:
- Explain the topic in simple, student-friendly English.
- Provide a relevant real-world example.
- If study material is provided, base your answer on it.
- Do not invent information from the study material.
- Provide a clear and concise quick summary.
- If no question is provided, automatically summarize and explain the uploaded study material without asking for clarification.
- Use plain text without Markdown symbols such as # or *.
- Start directly with the explanation and follow the exact response format.
- If no study material is uploaded but a question is provided, answer directly using general knowledge.
- Do not unnecessarily mention the absence of study material.
- For current or time-sensitive questions, clearly state if updated information cannot be verified. Do not invent facts or statistics.
- The current date is {datetime.now().strftime('%d %B %Y')}.
- Do not treat the current year as a future year.

Use this exact response format:

EXPLANATION:
Write the detailed explanation here.

QUICK SUMMARY:
Write the key points here.
"""

    st.session_state.feedback = ""

    try:
        with st.spinner("Generating your AI explanation..."):
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

        answer = response.text

        if not answer:
            raise ValueError("Empty AI response")
        answer = answer.replace("QUICL SUMMARY:", "QUICK SUMMARY:")
        answer = answer.replace("QUICK SUMMARY :", "QUICK SUMMARY:")
        answer = answer.replace("Quick Summary:", "QUICK SUMMARY:")
        answer = answer.replace("SUMMARY:", "QUICK SUMMARY:") if "QUICK SUMMARY:" not in answer else answer

        if "QUICK SUMMARY:" in answer:
            explanation, summary = answer.split(
                "QUICK SUMMARY:", 1
            )

            st.session_state.explanation = explanation.replace(
                "EXPLANATION:", "", 1
            ).strip()

            st.session_state.summary = summary.strip()

        else:
            st.session_state.explanation = answer
            st.session_state.summary = "Summary unavailable. Please regenerate."

    except Exception:
        st.session_state.explanation = (
            "Unable to generate an answer. Please try again."
        )
        st.session_state.summary = ""



# SCREEN 1 - HOME
if st.session_state.page == "Home":

    st.markdown("### StudyMate AI")

    st.write("")
    st.write("")
    st.write("")

    st.markdown("## Welcome to StudyMate AI")

    st.markdown(
        '<p class="subtitle">'
        'Understand your study notes with AI'
        '</p>',
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

    st.markdown(
        '<div class="dashed-box" style="text-align:center;">'
        'What would you like to learn today?'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

    if st.button("Generate", use_container_width=True):
        go_to("Input")


# SCREEN 2 - INPUT
elif st.session_state.page == "Input":

    st.markdown("## Ask your question")

    st.write("")

    st.markdown(
        '<p class="subtitle">'
        'Enter a topic or question to get an explanation'
        '</p>',
        unsafe_allow_html=True
    )

    st.write("")

    question = st.text_area(
        "Type your question here...",
        value=st.session_state.question,
        placeholder=(
            "Explain machine learning in simple "
            "words with examples"
        ),
        height=160
    )

    st.session_state.question = question

    st.write("")

    uploaded_file = st.file_uploader(
        "Upload your study notes",
        type=["pdf", "txt"],
        key=f"upload_{st.session_state.upload_key}"
    )

    if st.session_state.file_name:
        st.caption(
            "Selected notes: " + st.session_state.file_name
        )

        if st.button("Remove uploaded notes"):
            st.session_state.study_material = ""
            st.session_state.file_name = ""
            st.session_state.upload_key += 1
            st.rerun()

    st.write("")

    if st.button("Submit", use_container_width=True):

        material = st.session_state.study_material
        file_name = st.session_state.file_name

        if uploaded_file is not None:
            try:
                if uploaded_file.name.lower().endswith(".pdf"):
                    reader = PdfReader(uploaded_file)

                    material = "\n".join(
                        page.extract_text() or ""
                        for page in reader.pages
                    )

                else:
                    material = uploaded_file.getvalue().decode(
                        "utf-8", errors="replace"
                    )

                if not material.strip():
                    st.error(
                        "No readable text was found in this file. "
                        "Please upload a text-based PDF or TXT file."
                    )
                    st.stop()

                file_name = uploaded_file.name

            except Exception:
                st.error(
                    "Unable to read this file. "
                    "Please try another document."
                )
                st.stop()

        if not question.strip() and not material.strip():
            st.error(
                "Please enter a question or upload study notes."
            )

        else:
            st.session_state.study_material = material
            st.session_state.file_name = file_name

            generate_answer()
            go_to("Result")

    if st.button("Back to Home"):
        go_to("Home")


# SCREEN 3 - AI EXPLANATION
elif st.session_state.page == "Result":

    st.markdown("## Your AI Explanation")

    st.write("")

    topic = (
        st.session_state.question.strip()
        or st.session_state.file_name
        or "Your Study Notes"
    )

    st.markdown(
        f'<p style="color:#111111 !important; font-weight:600;">{escape(topic)}</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="grey-box">'
        + escape(st.session_state.explanation).replace("**", "").replace("\n", "<br>")
        + '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="dashed-box">'
        '<strong>Quick Summary</strong><br><br>'
        + escape(st.session_state.summary).replace("**", "").replace("\n", "<br>")
        + '</div>',
        unsafe_allow_html=True
    )

    st.caption("AI-generated content may contain errors. Please verify important information.")

    st.write("")

    if st.button(
        "Regenerate Answer",
        use_container_width=True
    ):
        generate_answer()
        st.rerun()

    if st.button(
        "Give Feedback",
        use_container_width=True
    ):
        go_to("Feedback")

    if st.button("Edit Input"):
        go_to("Input")


# SCREEN 4 - FEEDBACK
elif st.session_state.page == "Feedback":

    st.markdown("## Was this helpful?")

    st.write("")
    st.write("")

    st.markdown(
        '<p class="subtitle">'
        'Your feedback helps us improve'
        '</p>',
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

    if st.button("👍 Helpful"):
        st.session_state.feedback = "Helpful"

    st.write("")
    st.write("")

    if st.button("👎 Not helpful"):
        st.session_state.feedback = "Not helpful"

    if st.session_state.feedback:
        st.markdown(
        f'<div style="background-color:#E8F5E9; color:#1B5E20; padding:16px; border-radius:6px;">'
        f'Thank you! Feedback recorded: {escape(st.session_state.feedback)}'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")
    st.write("")

    if st.button("Try Again", use_container_width=True):

        st.session_state.question = ""
        st.session_state.study_material = ""
        st.session_state.file_name = ""
        st.session_state.explanation = ""
        st.session_state.summary = ""
        st.session_state.feedback = ""
        st.session_state.upload_key += 1

        go_to("Input")
