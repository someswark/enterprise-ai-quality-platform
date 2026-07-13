from app.models.run_models import AssessmentRun


class RunManager:

    def create_run(
        self,
        document_name,
        knowledge_model
    ):

        return AssessmentRun(
            document_name=document_name,
            knowledge_model=knowledge_model
        )