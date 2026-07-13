import uuid

from app.models.testcase_models import (
    EvaluationTestCase,
    EvaluationCategory,
    Difficulty,
    EvaluationMethod
)


class AccuracyGenerator:

    def generate(self, knowledge_model):

        testcases = []

        for fact in knowledge_model.facts:

            question = f"What is {fact.subject}?"

            testcases.append(

                EvaluationTestCase(

                    id=str(uuid.uuid4()),

                    category=EvaluationCategory.ACCURACY,

                    question=question,

                    expected_answer=fact.value,

                    reference_section=fact.subject,

                    difficulty=Difficulty.EASY,

                    evaluation_method=EvaluationMethod.SEMANTIC_SIMILARITY,

                    weight=1.0

                )

            )

        return testcases