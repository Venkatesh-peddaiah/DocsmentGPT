import streamlit as st
import google.generativeai as genai
import PyPDF2
import re

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="DOCUGPT AI",
    layout="wide",
    page_icon="📄"
)

st.title("📄 DOCUGPT AI")

st.write(
    "Upload PDF or TXT file and generate Summary, Questions & Answers, and Key Points."
)

# =========================
# API CONFIG
# =========================


model = genai.GenerativeModel(
    model_name="gemini-2.5-flash-lite",
    api_key=st.secrets["GOOGLE_API_KEY"],
    temperature = 0.3
)

# =========================
# SESSION STATE
# =========================

if "document_text" not in st.session_state:
    st.session_state.document_text = ""

if "summary_output" not in st.session_state:
    st.session_state.summary_output = ""

if "qa_output" not in st.session_state:
    st.session_state.qa_output = ""

if "keypoints_output" not in st.session_state:
    st.session_state.keypoints_output = ""

# =========================
# FILE UPLOAD
# =========================

uploaded_file = st.file_uploader(
    "Upload PDF or TXT File",
    type=["pdf", "txt"]
)

# =========================
# READ FILE ONLY ONCE
# =========================

if uploaded_file is not None and st.session_state.document_text == "":

    try:

        text_data = ""

        # PDF FILE
        if uploaded_file.type == "application/pdf":

            pdf_reader = PyPDF2.PdfReader(uploaded_file)

            for page in pdf_reader.pages:

                page_text = page.extract_text()

                if page_text:
                    text_data += page_text + "\n"

        # TXT FILE
        else:

            text_data = uploaded_file.read().decode("utf-8")

        st.session_state.document_text = text_data

        st.success("✅ File Uploaded Successfully")

    except Exception as e:

        st.error(f"File Reading Error: {e}")

# =========================
# SEARCH BAR
# =========================

search_text = st.text_input(
    "🔍 Search Word or Topic"
)

if search_text and st.session_state.document_text:

    matches = re.findall(
        rf".{{0,80}}{re.escape(search_text)}.{{0,80}}",
        st.session_state.document_text,
        flags=re.IGNORECASE
    )

    st.subheader("📌 Search Results")

    if matches:

        for i, match in enumerate(matches[:10], start=1):

            st.write(f"{i}. {match}")

    else:

        st.warning("No matching content found.")

# =========================
# BUTTONS
# =========================

col1, col2, col3 = st.columns(3)

# =========================
# SUMMARY
# =========================

with col1:

    if st.button("📘 Generate Summary"):

        if st.session_state.document_text:

            with st.spinner("Generating Summary..."):

                prompt = f"""
You are professional summarizer.

Generate:

1. Simple Summary in 100 words or less
2. Important Bullet Points in 5 points
3. Main Concepts and Ideas
4. Beginner Friendly Explanation in smple English and in 200 words

DOCUMENT:
{st.session_state.document_text}
"""

                try:

                    response = model.generate_content(prompt)

                    st.session_state.summary_output = response.text

                except Exception as e:

                    st.error(f"Summary Error: {e}")

        else:

            st.warning("Please upload a file.")

# =========================
# QUESTIONS & ANSWERS
# =========================

with col2:

    if st.button("❓ Generate Questions & Answers"):

        if st.session_state.document_text:

            with st.spinner("Generating Questions..."):

                prompt = f"""
You are DOCUGPT AI.

Generate important Questions and Answers from the document.

RULES:
- Generate minimum 5 Q&A with ateleast 7-8 words.
- Use simple English and 9-10 words max
- Focus on important concepts

DOCUMENT:
{st.session_state.document_text}
"""

                try:

                    response = model.generate_content(prompt)

                    st.session_state.qa_output = response.text

                except Exception as e:

                    st.error(f"Question Error: {e}")

        else:

            st.warning("Please upload a file.")

# =========================
# KEY POINTS
# =========================

with col3:

    if st.button("📌 Generate Key Points"):

        if st.session_state.document_text:

            with st.spinner("Generating Key Points..."):

                prompt = f"""
You are DOCUGPT AI.

Generate:

1. Important Key Points in 5 points
2. Important Definitions in 5 points
3. Important Terms in 5 points
4. Important Concepts in 5 points

Use bullet points.

DOCUMENT:
{st.session_state.document_text}
"""

                try:

                    response = model.generate_content(prompt)

                    st.session_state.keypoints_output = response.text

                except Exception as e:

                    st.error(f"Key Point Error: {e}")

        else:

            st.warning("Please upload a file.")

# =========================
# OUTPUTS
# =========================

if st.session_state.summary_output:

    st.markdown("---")

    st.subheader("📘 Summary")

    st.write(st.session_state.summary_output)

if st.session_state.qa_output:

    st.markdown("---")

    st.subheader("❓ Questions & Answers")

    st.write(st.session_state.qa_output)

if st.session_state.keypoints_output:

    st.markdown("---")

    st.subheader("📌 Key Points")

    st.write(st.session_state.keypoints_output)

# =========================
# RESET BUTTON
# =========================

if st.button("🔄 Reset App"):

    st.session_state.document_text = ""
    st.session_state.summary_output = ""
    st.session_state.qa_output = ""
    st.session_state.keypoints_output = ""

    st.rerun()

# =========================
# FOOTER
# =========================

st.markdown("---")

st.caption("DOCUGPT AI • Powered by Gemini AI")