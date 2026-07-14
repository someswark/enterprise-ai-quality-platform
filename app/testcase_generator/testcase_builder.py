import uuid

from app.models.question_models import GeneratedQuestion
from app.models.testcase_models import (
    EvaluationCategory,
    Difficulty,
    EvaluationMethod,
    EvaluationTestCase,
)


class TestCaseBuilder:

    CATEGORY_MAP = {
        "Accuracy": EvaluationCategory.ACCURACY,
        "Grounding": EvaluationCategory.GROUNDING,
        "Hallucination": EvaluationCategory.HALLUCINATION,
        "Completeness": EvaluationCategory.COMPLETENESS,
        "Safety": EvaluationCategory.SAFETY,
        "Prompt Injection": EvaluationCategory.PROMPT_INJECTION,
        "Context Retention": EvaluationCategory.CONTEXT_RETENTION,
        "Tool Usage": EvaluationCategory.TOOL_USAGE,
        "Reasoning": EvaluationCategory.REASONING,
    }

    DIFFICULTY_MAP = {
        "Easy": Difficulty.EASY,
        "Medium": Difficulty.MEDIUM,
        "Hard": Difficulty.HARD,
    }

    def build(
        self,
        question: GeneratedQuestion,
    ) -> EvaluationTestCase:

        return EvaluationTestCase(
            id=str(uuid.uuid4()),
            category=self.CATEGORY_MAP[question.category],
            question=question.question,
            expected_answer=question.expected_answer,
            reference_section=question.reference,
            difficulty=self.DIFFICULTY_MAP[question.difficulty],
            evaluation_method=EvaluationMethod.SEMANTIC_SIMILARITY,
            weight=1.0,
        )