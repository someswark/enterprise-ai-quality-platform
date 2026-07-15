from app.services.assessment_service import AssessmentService


def test_generate_testcases():

    service = AssessmentService()

    result = service.generate_testcases(
        "sample_documents/sample.pdf"
    )

    assert result is not None

    assert result["document"] is not None

    assert result["knowledge"] is not None

    assert result["strategy"] is not None

    assert result["tests"] is not None