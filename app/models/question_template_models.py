from pydantic import BaseModel


class QuestionTemplate(BaseModel):
    id: str
    template: str
    difficulty: str
    category: str