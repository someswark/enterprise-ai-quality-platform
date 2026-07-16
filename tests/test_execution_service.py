import uuid

from app.models.testcase_models import (
    Difficulty,
    EvaluationCategory,
    EvaluationMethod,
    EvaluationTestCase,
)
from app.services.execution_service import ExecutionService


def test_execution_service():

    testcase = EvaluationTestCase(
        id=str(uuid.uuid4()),
        category=EvaluationCategory.ACCURACY,
        question="How many Annual Leave days?",
        expected_answer="20 days",
        difficulty=Difficulty.EASY,
        evaluation_method=EvaluationMethod.SEMANTIC_SIMILARITY,
    )

    service = ExecutionService()

    results = service.execute(
        [testcase]
    )

    assert len(results) == 1

    assert results[0].expected_answer == "20 days"

    assert results[0].actual_answer == "20 days"