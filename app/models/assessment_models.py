from datetime import datetime

from pydantic import BaseModel, Field

from app.models.document_models import Document
from app.models.knowledge_models import KnowledgeModel
from app.models.strategy_models import AssessmentStrategy
from app.models.testcase_models import EvaluationTestCase


class AssessmentResult(BaseModel):

    document: Document

    knowledge: KnowledgeModel

    strategy: AssessmentStrategy

    tests: list[EvaluationTestCase]

    generated_at: datetime = Field(default_factory=datetime.now)

    processing_time_ms: float = 0