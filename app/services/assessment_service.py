from app.core.pipeline.assessment_pipeline import AssessmentPipeline


class AssessmentService:

    def __init__(self):
        self.pipeline = AssessmentPipeline()

    def generate_testcases(self, file_path):

        return self.pipeline.run(file_path)