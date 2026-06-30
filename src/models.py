from typing import List, Optional
from pydantic import BaseModel


class Field(BaseModel):
    value: str
    source: str
    confidence: float


class Skill(BaseModel):
    name: str
    source: str
    confidence: float


class Candidate(BaseModel):
    candidate_id: Optional[str] = None
    full_name: Optional[Field] = None
    emails: List[Field] = []
    phones: List[Field] = []
    location: Optional[Field] = None
    skills: List[Skill] = []