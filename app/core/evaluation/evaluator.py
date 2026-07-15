from app.models.evaluation_models import EvaluationResult, TestStatus
from app.core.evaluation.semantic_similarity import SemanticSimilarity


class Evaluator:

    def __init__(self):
        self.similarity = SemanticSimilarity()

    def evaluate(self, testcase, actual_answer: str) -> EvaluationResult:

        score = self.similarity.score(
            testcase.expected_answer,
            actual_answer,
        )

        status = (
            TestStatus.PASS
            if score >= 1.0
            else TestStatus.FAIL
        )

        reason = (
            "Expected answer matched."
            if status == TestStatus.PASS
            else "Expected answer did not match."
        )

        return EvaluationResult(
            testcase_id=testcase.id,
            question=testcase.question,
            expected=testcase.expected_answer,
            actual=actual_answer,
            score=score,
            status=status,
            reason=reason,
        )

    def evaluate_all(
        self,
        testcases,
        execution_results,
    ):

        results = []

        for testcase, execution in zip(testcases, execution_results):

            results.append(
                self.evaluate(
                    testcase,
                    execution.actual_answer,
                )
            )

        return results