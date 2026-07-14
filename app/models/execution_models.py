from app.models.retrieval_models import RetrievedChunk

from pydantic import BaseModel, Field


class ExecutionResult(BaseModel):

    testcase_id: str

    question: str

    expected_answer: str

    actual_answer: str

    retrieved_chunks: list[RetrievedChunk] = Field(default_factory=list)