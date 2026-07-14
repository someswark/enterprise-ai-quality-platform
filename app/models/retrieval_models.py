from pydantic import BaseModel


class RetrievedChunk(BaseModel):
    text: str
    section: str
    page_number: int
    retrieval_score: float = 1.0