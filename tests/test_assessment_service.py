from app.services.assessment_service import AssessmentService


def test_generate_testcases():

    service = AssessmentService()

    result = service.generate_testcases(
        "sample_documents/sample.pdf"
    )

    assert result is not None