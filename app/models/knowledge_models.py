from pydantic import BaseModel
from pydantic import BaseModel, Field
from typing import List
import uuid

class Fact(BaseModel):

    id: str = Field(default_factory=lambda: str(uuid.uuid4()))

    subject: str

    predicate: str

    value: str

    source_section: str = ""

    page_number: int = 1

    document_name: str = ""


class Definition(BaseModel):
    term: str
    definition: str


class ProcedureStep(BaseModel):
    procedure: str
    step_number: int
    instruction: str


class KnowledgeModel(BaseModel):
    facts: List[Fact] = []
    definitions: List[Definition] = []
    procedures: List[ProcedureStep] = []
