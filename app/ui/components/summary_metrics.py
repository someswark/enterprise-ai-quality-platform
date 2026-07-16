import streamlit as st


def render_metrics(result):

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Facts",
        len(result.knowledge.facts),
    )

    c2.metric(
        "Generated Tests",
        len(result.tests),
    )

    c3.metric(
        "Strategies",
        len(result.strategy.items),
    )