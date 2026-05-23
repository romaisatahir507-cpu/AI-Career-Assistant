# Main app

#-----------------  Import libraries  --------------------

import os
import pickle
import streamlit as st
from utils.preprocess import preprocess_text
from PyPDF2 import PdfReader
from docx import Document
from skills_database import SKILLS_DB


#-------------- Skill Extraction Function ----------------

def extract_skills(text):
    text = text.lower()
    found_skills = set()
    for skill in SKILLS_DB:
        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, text):
            found_skills.add(skill)

    return " ".join(found_skills)
    

#----------------- Page Configuration --------------------

st.set_page_config(
    page_title = "AI Career Assistant",
    layout = "wide"
)

#----------------- Custom CSS for better UI -------------------

st.markdown("""
<style>

.stApp {
    background-color : #0B1120;
}

/* Buttons */
.stButton > button {
    border-radius : 12px;
    height : 3em;
    font-weight: bold;
    background-color : #00F5D4;
    color : black;
    border : none;
}

/* Text Area */
.stTextArea textarea {
    border-radius : 10px;
    background-color : #111827;
    color : white;
}

/* Success Message */
.stSuccess {
    border-radius : 10px;
}

</style>
""", unsafe_allow_html=True)

#----------------- Load Model -----------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model_path = os.path.join(BASE_DIR, "career_model.pkl")
vectorizer_path = os.path.join(BASE_DIR, "vectorizer.pkl")

with open(model_path, "rb") as f:
    model = pickle.load(f)

with open(vectorizer_path, "rb") as f:
    vectorizer = pickle.load(f)


#------------------ Side Bar ------------------

st.sidebar.title("AI Career Assistant")

st.sidebar.markdown("""
### Features
- Career Prediction
- Skill Analysis
- Resume Upload
- AI Suggestions
""")

#----------------- RESUME Upload Section -----------------

st.subheader("Upload Resume")

uploaded_file = st.file_uploader("Upload your resume", type=["pdf", "docx", "txt"])

resume_text = ""

if uploaded_file is not None:

    # TXT File
    if uploaded_file.type == "text/plain":
        resume_text = uploaded_file.read().decode("utf-8")
    
    # PDF File
    elif uploaded_file.type == "application/pdf":
        pdf_reader = PdfReader(uploaded_file)

        for page in pdf_reader.pages:
            resume_text += page.extract_text()

    # DOCX File
    elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":

        doc = Document(uploaded-file)

        for para in doc.paragraphs:
            resume_text += para.text + "\n"

    # Automatically put extracted text into textbox
    st.session_state.skills = resume_text 

    st.success("Resume Uploaded successfully!")

    # ------ Auto Prediction -------

    clean_text = preprocess_text(resume_text)

    vectorized_input = vectorizer.transform([clean_text])

    prediction = model.predict(vectorized_input)[0]

    st.success(f"Suggested Career : {prediction}")

   # Show extracted text

    with st.expander("View Extracted Resume Text"):
        st.write(resume_text[:3000])


#----------------- Main Header -----------------

st.markdown("""
<h1 style = 'text-align: center; color: #00F5D4;'>
AI Career Assistant (Offline)
</h1> 
""", unsafe_allow_html=True)

st.write("Enter your skills and get career suggestions !")


#----------------- Session State ---------------

if "skills" not in st.session_state:
    st.session_state.skills = ""

#---------------- Reset Function ----------------

def clear_text():
    st.session_state.skills = ""

#----------------- Text Area ------------------

user_input = st.text_area(
    "Enter your skills or upload resume",
    value=st.session_state.skills,
    key="skills_box",
    height=250
)

# Update session state
st.session_state.skills = user_input


#-------------- Buttons ----------------

col1, col2 = st.columns(2)

with col1:
    if st.button("Predict Career"):

        if user_input.strip() == "":
            st.warning("Please enter your skills to get career suggestions.")
        else:
            clean_text = preprocess_text(user_input)
            vectorized_input = vectorizer.transform([clean_text])
            prediction = model.predict(vectorized_input)[0]

            st.success(f"Suggested Career: {prediction}")

with col2:
    st.button("Reset", on_click=clear_text)



