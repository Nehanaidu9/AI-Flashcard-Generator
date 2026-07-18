import os
import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from PyPDF2 import PdfReader
from docx import Document

# ---------------------------------
# Load API Key
# ---------------------------------
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("GOOGLE_API_KEY not found")
    st.stop()

# ---------------------------------
# Gemini Model
# ---------------------------------
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    google_api_key=api_key,
    temperature=0.5
)

# ---------------------------------
# Streamlit Config
# ---------------------------------
st.set_page_config(
    page_title="AI Flashcard Generator",
    page_icon="📚",
    layout="wide"
)

# ---------------------------------
# CSS
# ---------------------------------
st.markdown("""
<style>
.main-title{
    text-align:center;
    color:#4F46E5;
    font-size:40px;
    font-weight:bold;
}
.card{
    background:#F8F9FA;
    padding:20px;
    border-radius:10px;
    border-left:5px solid #4F46E5;
    margin:10px 0;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------
# Title
# ---------------------------------
st.markdown(
    "<div class='main-title'>📚 AI Flashcard Generator</div>",
    unsafe_allow_html=True
)

# ---------------------------------
# Sidebar
# ---------------------------------
st.sidebar.title("Settings")

difficulty = st.sidebar.selectbox(
    "Difficulty",
    ["Beginner", "Intermediate", "Advanced"]
)

language = st.sidebar.selectbox(
    "Language",
    ["English", "Hindi", "Telugu"]
)

# ---------------------------------
# File Upload
# ---------------------------------
uploaded_file = st.file_uploader(
    "Upload Notes",
    type=["pdf", "docx", "txt"]
)

file_text = ""

if uploaded_file:

    if uploaded_file.name.endswith(".pdf"):

        reader = PdfReader(uploaded_file)

        for page in reader.pages:
            text = page.extract_text()

            if text:
                file_text += text

    elif uploaded_file.name.endswith(".docx"):

        doc = Document(uploaded_file)

        for para in doc.paragraphs:
            file_text += para.text + "\n"

    elif uploaded_file.name.endswith(".txt"):

        file_text = uploaded_file.read().decode()

# ---------------------------------
# Topic
# ---------------------------------
topic = st.text_input(
    "Enter Topic",
    placeholder="Example: Artificial Intelligence"
)

# ---------------------------------
# AI Function
# ---------------------------------
# Function
def generate_content(topic, notes):
    prompt = f"""
    Topic: {topic}

    Notes:
    {notes}

    Generate study material.
    """
    response = llm.invoke(prompt)
    return response.content


# Button
if st.button("Generate Study Material"):
    if not topic and not file_text:
        st.warning("Please enter a topic or upload notes.")
    else:
        with st.spinner("Generating Study Material..."):
            result = generate_content(topic, file_text)
            st.success("Study Material Generated Successfully!")
            st.markdown(result)
# ---------------------------------
# Footer
# ---------------------------------
st.markdown("---")
st.caption("📚 AI Study Assistant using Gemini + Streamlit")