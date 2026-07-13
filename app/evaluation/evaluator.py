from app.models.evaluation_models import (
    EvaluationResult,
    TestStatus
)

from app.evaluation.semantic_similarity import (
    SemanticSimilarity
)


class Evaluator:

    def __init__(self):

        self.similarity = SemanticSimilarity()

    def evaluate(
        self,
        testcase,
        answer: str
    ) -> EvaluationResult:

        score = self.similarity.score(
            testcase.expected_answer,
            answer
        )

        status = (
            TestStatus.PASS
            if score >= 1.0
            else TestStatus.FAIL
        )

        return EvaluationResult(

            testcase_id=testcase.id,

            question=testcase.question,

            expected=testcase.expected_answer,

            actual=answer,

            score=score,

            status=status,

            reason="Exact semantic match"
            if status == TestStatus.PASS
            else "Answer mismatch"

        )