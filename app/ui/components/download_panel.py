import streamlit as st


def render_download(df):

    st.download_button(
        "📥 Download CSV",
        df.to_csv(index=False),
        file_name="generated_testcases.csv",
        mime="text/csv",
    )