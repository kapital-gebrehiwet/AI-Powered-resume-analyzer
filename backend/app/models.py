"""
Data Models for API Requests and Responses

This file defines the structure of data that flows through our API.
Think of these as "templates" that ensure data is in the correct format.
"""

from pydantic import BaseModel
from typing import List, Optional


class ResumeAnalysisRequest(BaseModel):
    """
    What the mobile app sends to the backend
    - job_description: The job posting text (optional)
    - job_title: The job title (optional)
    """
    job_description: Optional[str] = None
    job_title: Optional[str] = None


class Skill(BaseModel):
    """Represents a single skill found in the resume"""
    name: str
    confidence: float  # How confident we are this is a skill (0.0 to 1.0)


class MissingKeyword(BaseModel):
    """A keyword that's in the job description but missing from resume"""
    keyword: str
    importance: str  # "high", "medium", "low"
    suggestion: str  # How to add this keyword


class ImprovementSuggestion(BaseModel):
    """A suggestion to improve the resume"""
    category: str  # "skills", "keywords", "formatting", etc.
    message: str
    priority: str  # "high", "medium", "low"


class ResumeAnalysisResponse(BaseModel):
    """
    What the backend sends back to the mobile app
    This contains all the analysis results
    """
    # Extracted information
    extracted_skills: List[Skill]
    total_skills_count: int
    
    # ATS Score (0-100)
    ats_score: float
    ats_breakdown: dict  # Detailed score breakdown
    
    # Missing keywords
    missing_keywords: List[MissingKeyword]
    missing_keywords_count: int
    
    # Suggestions
    improvement_suggestions: List[ImprovementSuggestion]
    
    # Summary
    summary: str
    overall_feedback: str

