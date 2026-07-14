from pydantic import BaseModel
from typing import List


class DocumentSection(BaseModel):
    id: str
    title: str
    content: str
    page_number: int


class Document(BaseModel):
    filename: str
    sections: List[DocumentSection]
