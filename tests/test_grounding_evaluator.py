from app.core.evaluation.grounding_evaluator import (
    GroundingEvaluator,
)

from app.models.execution_models import (
    ExecutionResult,
)

from app.models.retrieval_models import (
    RetrievedChunk,
)


class DummyTestcase:

    reference_section = "Leave Policy"


def test_grounding():

    result = ExecutionResult(

        testcase_id="1",

        question="Q",

        expected_answer="20",

        actual_answer="20",

        retrieved_chunks=[

            RetrievedChunk(

                text="Annual Leave is 20 days.",

                section="Leave Policy",

                page_number=7,

                retrieval_score=0.98,

            )

        ],

    )

    evaluator = GroundingEvaluator()

    assert evaluator.evaluate(
        DummyTestcase(),
        result,
    )