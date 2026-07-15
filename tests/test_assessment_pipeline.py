#from app.pipeline.assessment_pipeline import AssessmentPipeline
from app.core.pipeline.assessment_pipeline import AssessmentPipeline
from app.ingestion.readers.factory import DocumentReaderFactory


def test_pipeline():

    pipeline = AssessmentPipeline()

    result = pipeline.run("sample_documents/sample.pdf")

    assert result["document"] is not None

    assert result["knowledge"] is not None

    assert result["strategy"] is not None

    assert result["tests"] is not None
    
