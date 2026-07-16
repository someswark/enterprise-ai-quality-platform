import streamlit as st


def render_upload():

    return st.file_uploader(
        "Upload Knowledge Document",
        type=["pdf", "docx", "txt"],
    )