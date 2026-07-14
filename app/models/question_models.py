from pydantic import BaseModel


class GeneratedQuestion(BaseModel):
    question: str
    expected_answer: str
    difficulty: str
    category: str
    reference: str