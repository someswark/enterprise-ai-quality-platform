import streamlit as st


def render_upload():

    uploaded_file = st.file_uploader(
        "📄 Upload Knowledge Document",
        type=["pdf", "docx", "txt"],
    )

    return uploaded_file