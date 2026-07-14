from enum import Enum
from pydantic import BaseModel


class TestStatus(str, Enum):
    PASS = "PASS"
    FAIL = "FAIL"
    WARNING = "WARNING"


class EvaluationResult(BaseModel):

    testcase_id: str

    question: str

    expected: str

    actual: str

    score: float

    status: TestStatus

    reason: str


class EvaluationSummary(BaseModel):

    total: int

    passed: int

    failed: int

    average_score: float
