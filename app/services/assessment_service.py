from app.core.pipeline.assessment_pipeline import AssessmentPipeline


class AssessmentService:
    """
    Public interface to the Enterprise AI Quality Assessment Platform.
    """

    def __init__(self):
        self.pipeline = AssessmentPipeline()

    def generate_testcases(self, file_path: str):
        """
        Generate evaluation test cases from a document.
        """
        return self.pipeline.run(file_path)