from app.core.execution.execution_engine import ExecutionEngine

#from app.core.providers.mock_provider import MockProvider
from app.providers.mock_provider import MockProvider

from app.models.testcase_models import (
    EvaluationCategory,
    Difficulty,
    EvaluationMethod,
    EvaluationTestCase,
)


def test_execution():

    testcase = EvaluationTestCase(

        id="1",

        category=EvaluationCategory.ACCURACY,

        question="What is Annual Leave?",

        expected_answer="20 days",

        reference_section="Leave",

        difficulty=Difficulty.EASY,

        evaluation_method=EvaluationMethod.SEMANTIC_SIMILARITY,

        weight=1.0,

    )

    engine = ExecutionEngine(
        MockProvider()
    )

    results = engine.execute([testcase])

    assert len(results) == 1

    assert results[0].actual_answer == "20 days"