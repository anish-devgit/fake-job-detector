"""
Pydantic models for request/response validation
"""

from pydantic import BaseModel, Field
from typing import List

class JobPostingRequest(BaseModel):
    """Request model for job posting analysis"""
    text: str = Field(
        ...,
        description="Combined job posting text (title, description, requirements, etc.)",
        min_length=10
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "text": "Senior Software Engineer at TechCorp. We are looking for experienced developers..."
            }
        }

class AnalysisResponse(BaseModel):
    """Response model for job posting analysis"""
    probability: float = Field(
        ...,
        description="Probability that the job posting is fraudulent (0-1)",
        ge=0.0,
        le=1.0
    )
    risk_level: str = Field(
        ...,
        description="Risk level: LOW, MEDIUM, or HIGH"
    )
    suspicious_keywords: List[str] = Field(
        default_factory=list,
        description="Top suspicious keywords found in the posting"
    )
    explanation: str = Field(
        ...,
        description="Human-readable explanation of the analysis"
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "probability": 0.85,
                "risk_level": "HIGH",
                "suspicious_keywords": ["urgent", "payment", "advance", "guarantee", "easy money"],
                "explanation": "This job posting has strong indicators of being fraudulent. We recommend extreme caution."
            }
        }

class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    message: str
    model_loaded: bool
