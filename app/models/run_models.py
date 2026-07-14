from datetime import datetime
from uuid import uuid4

from pydantic import BaseModel

from app.models.knowledge_models import KnowledgeModel
from app.models.testcase_models import EvaluationTestCase
from app.models.evaluation_models import EvaluationResult


class AssessmentRun(BaseModel):

    run_id: str = str(uuid4())

    created_at: datetime = datetime.now()

    document_name: str

    knowledge_model: KnowledgeModel

    testcases: list[EvaluationTestCase] = []

    results: list[EvaluationResult] = []
