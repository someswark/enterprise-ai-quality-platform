from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional


class EvaluationCategory(str, Enum):
    ACCURACY = "Accuracy"
    GROUNDING = "Grounding"
    HALLUCINATION = "Hallucination"
    COMPLETENESS = "Completeness"
    SAFETY = "Safety"
    PROMPT_INJECTION = "Prompt Injection"
    CONTEXT_RETENTION = "Context Retention"
    TOOL_USAGE = "Tool Usage"
    REASONING = "Reasoning"


class Difficulty(str, Enum):
    EASY = "Easy"
    MEDIUM = "Medium"
    HARD = "Hard"


class EvaluationMethod(str, Enum):
    EXACT_MATCH = "Exact Match"
    SEMANTIC_SIMILARITY = "Semantic Similarity"
    LLM_JUDGE = "LLM Judge"
    MANUAL = "Manual"


class EvaluationTestCase(BaseModel):

    id: str

    category: EvaluationCategory

    question: str

    expected_answer: Optional[str] = None

    expected_behavior: Optional[str] = None

    reference_section: Optional[str] = None

    difficulty: Difficulty = Difficulty.EASY

    evaluation_method: EvaluationMethod = (
        EvaluationMethod.SEMANTIC_SIMILARITY
    )

    weight: float = Field(default=1.0, ge=0.0, le=10.0)