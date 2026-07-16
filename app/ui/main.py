import tempfile
from pathlib import Path

import pandas as pd
import streamlit as st

from app.services.assessment_service import AssessmentService

from app.ui.components.download_panel import render_download
from app.ui.components.header import render_header
from app.ui.components.summary_metrics import render_metrics
from app.ui.components.testcase_table import render_table
from app.ui.components.upload_panel import render_upload


render_header()

uploaded_file = render_upload()

if uploaded_file:

    st.success(
        f"Selected File : {uploaded_file.name}"
    )

    if st.button(
        "🚀 Generate Test Cases",
        use_container_width=True,
    ):

        with st.spinner(
            "Generating AI evaluation test cases..."
        ):

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=Path(uploaded_file.name).suffix,
            ) as tmp:

                tmp.write(
                    uploaded_file.getbuffer()
                )

                temp_file = tmp.name

            service = AssessmentService()

            result = service.generate_testcases(
                temp_file
            )

        st.success(
            f"Successfully generated {len(result.tests)} test cases."
        )

        render_metrics(result)

        rows = []

        for tc in result.tests:

            rows.append(
                {
                    "Category": tc.category.value,
                    "Question": tc.question,
                    "Expected Answer": tc.expected_answer,
                    "Difficulty": tc.difficulty.value,
                    "Weight": tc.weight,
                    "Evaluation Method": tc.evaluation_method.value,
                }
            )

        df = pd.DataFrame(rows)

        st.divider()

        col1, col2 = st.columns([1, 1])

        with col1:

            category = st.selectbox(
                "Category",
                [
                    "All",
                    "Accuracy",
                    "Grounding",
                ],
            )

        with col2:

            search = st.text_input(
                "🔍 Search Question"
            )

        if category != "All":

            df = df[
                df["Category"] == category
            ]

        if search:

            df = df[
                df["Question"].str.contains(
                    search,
                    case=False,
                    na=False,
                )
            ]

        render_table(df)

        st.divider()

        st.subheader("Category Statistics")

        counts = (
            df["Category"]
            .value_counts()
        )

        cols = st.columns(len(counts))

        for i, (category_name, count) in enumerate(
            counts.items()
        ):

            cols[i].metric(
                category_name,
                count,
            )

        st.divider()

        render_download(
            df,
            uploaded_file.name,
        )