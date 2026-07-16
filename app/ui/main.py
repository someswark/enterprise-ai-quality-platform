import streamlit as st
import tempfile
from pathlib import Path

from app.services.assessment_service import AssessmentService

from app.ui.components.download_panel import render_download
from app.ui.components.header import render_header
from app.ui.components.summary_metrics import render_metrics
from app.ui.components.testcase_table import render_table
from app.ui.components.upload_panel import render_upload

render_header()

uploaded_file = render_upload()

if uploaded_file:

    if st.button(
        "🚀 Generate Test Cases",
        use_container_width=True,
    ):

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=Path(uploaded_file.name).suffix,
        ) as tmp:

            tmp.write(uploaded_file.getbuffer())

            temp_file = tmp.name

        service = AssessmentService()

        result = service.generate_testcases(temp_file)

        render_metrics(result)

        df = render_table(result)

        render_download(df)