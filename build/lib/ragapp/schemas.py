from enum import Enum
from typing import Literal
from pydantic import BaseModel, Field, model_validator

class QuestionType(str, Enum):
    SINGLE = "single_passage"
    MULTI = "multi_passage"
    UNANSWERABLE = "unanswerable"

class GoldEvidence(BaseModel):
    doc_id: str                         # e.g. "nist-csf-2.0"
    page: int = Field(ge=1)             # PDF page number, 1-indexed
    quote: str = Field(min_length=15)   # exact text copied from the PDF

class EvalItem(BaseModel):
    id: str
    question: str
    type: QuestionType
    expected_answer: str
    evidence: list[GoldEvidence] = []
    split: Literal["dev", "test"]

    @model_validator(mode="after")
    def evidence_matches_type(self):
        n = len(self.evidence)
        if self.type == QuestionType.UNANSWERABLE and n != 0:
            raise ValueError("unanswerable items must have no evidence")
        if self.type == QuestionType.SINGLE and n != 1:
            raise ValueError("single_passage items need exactly 1 evidence")
        if self.type == QuestionType.MULTI and n < 2:
            raise ValueError("multi_passage items need 2+ evidence")
        return self