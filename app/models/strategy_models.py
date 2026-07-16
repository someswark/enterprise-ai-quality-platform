from enum import Enum

from pydantic import BaseModel


class StrategyType(str, Enum):
    ACCURACY = "Accuracy"
    GROUNDING = "Grounding"
    HALLUCINATION = "Hallucination"
    COMPLETENESS = "Completeness"
    SAFETY = "Safety"
    PROMPT_INJECTION = "Prompt Injection"
    CONTEXT_RETENTION = "Context Retention"
    TOOL_USAGE = "Tool Usage"
    REASONING = "Reasoning"


class StrategyItem(BaseModel):
    strategy: StrategyType
    enabled: bool
    test_count: int
    reason: str


class AssessmentStrategy(BaseModel):
    items: list[StrategyItem]   
