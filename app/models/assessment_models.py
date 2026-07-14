from pydantic import BaseModel

from app.models.execution_models import ExecutionResult
from app.models.evaluation_models import EvaluationResult


class AssessmentSummary(BaseModel):

    total_tests: int

    passed: int

    failed: int

    accuracy_score: float


class AssessmentResult(BaseModel):

    execution_results: list[ExecutionResult]

    evaluation_results: list[EvaluationResult]

    summary: AssessmentSummary