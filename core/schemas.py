from pydantic import BaseModel, Field
from typing import List

class ResumeMatchSchema(BaseModel):
    match_score: int = Field(description="Overall match score out of 100")
    overall_match_percent: int
    ats_score: int
    matched_keywords: List[str]
    missing_keywords: List[str]
    strength_summary: str
    improvement_suggestions: List[str]