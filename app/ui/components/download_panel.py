from pathlib import Path

import streamlit as st


def render_download(df, document_name):

    filename = (
        Path(document_name).stem
        + "_generated_testcases.csv"
    )

    st.download_button(
        label="📥 Download CSV",
        data=df.to_csv(index=False),
        file_name=filename,
        mime="text/csv",
    )