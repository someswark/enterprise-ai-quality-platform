import streamlit as st

from app.config.settings import FRAMEWORK_NAME, VERSION


def render_header():
    st.set_page_config(
        page_title=FRAMEWORK_NAME,
        page_icon="🤖",
        layout="wide",
    )

    st.title(f"🤖 {FRAMEWORK_NAME}")
    st.caption(f"Version {VERSION}")
    st.divider()