import streamlit as st


def render_table(df):

    st.subheader("Generated Test Cases")

    st.dataframe(
        df,
        hide_index=True,
        use_container_width=True,
    )