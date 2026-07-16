import streamlit as st


def render_metrics(result):

    total_categories = len(
        {
            tc.category.value
            for tc in result.tests
        }
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Facts",
        len(result.knowledge.facts),
    )

    col2.metric(
        "Generated Tests",
        len(result.tests),
    )

    col3.metric(
        "Strategies",
        len(result.strategy.items),
    )

    col4.metric(
        "Categories",
        total_categories,
    )