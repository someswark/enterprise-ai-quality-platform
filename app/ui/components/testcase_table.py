import pandas as pd
import streamlit as st


def render_table(result):

    rows = []

    for tc in result.tests:

        rows.append(
            {
                "Category": tc.category.value,
                "Question": tc.question,
                "Expected Answer": tc.expected_answer,
                "Reference": tc.reference_section,
                "Difficulty": tc.difficulty.value,
            }
        )

    df = pd.DataFrame(rows)

    st.dataframe(
        df,
        hide_index=True,
        use_container_width=True,
    )

    return df