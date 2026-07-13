from pydantic import BaseModel
from typing import List


class Fact(BaseModel):
    subject: str
    predicate: str
    value: str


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