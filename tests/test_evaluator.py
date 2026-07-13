import uuid

from app.evaluation.evaluator import Evaluator

from app.models.testcase_models import (
    EvaluationTestCase,
    EvaluationCategory,
)


def test_evaluator():

    testcase = EvaluationTestCase(

        id=str(uuid.uuid4()),

       category=EvaluationCategory.ACCURACY,

        question="How many annual leave days?",

        expected_answer="20 days"

    )

    evaluator = Evaluator()

    result = evaluator.evaluate(
        testcase,
        "20 days"
    )

    assert result.status.value == "PASS"

    assert result.score == 1.0