import streamlit as st

from app.services.assessment_service import AssessmentService


st.set_page_config(
    page_title="Enterprise AI Quality Assessment Platform",
    page_icon="🤖",
    layout="wide",
)

st.title("🤖 Enterprise AI Quality Assessment Platform")

uploaded_file = st.file_uploader(
    "Select a document",
    type=["pdf", "docx", "txt"],
)

if uploaded_file:

    st.success(uploaded_file.name)

    if st.button("Generate Test Cases"):

        st.info("Connecting to Assessment Service...")