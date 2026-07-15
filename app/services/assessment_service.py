from app.core.pipeline.assessment_pipeline import AssessmentPipeline


class AssessmentService:
    """
    Public interface for the Enterprise AI Quality Assessment Platform.
    """

    def __init__(self):
        self.pipeline = AssessmentPipeline()

    def generate_testcases(self, file_path: str):
        """
        Generate test cases from the supplied document.
        """
        return self.pipeline.run(file_path)