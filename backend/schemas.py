"""
Pydantic Schemas Module

Defines request/response models for API validation and serialization.
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class CareerPlanRequest(BaseModel):
    """
    Request model for the career plan generation endpoint.
    
    Validates incoming JSON payload from frontend.
    """
    year: str = Field(..., min_length=1, max_length=50, description="Year of study (e.g., '2nd Year', 'Final Year')")
    cgpa: str = Field(..., min_length=1, max_length=20, description="CGPA or marks range (e.g., '8.5', '7-7.5')")
    skills: str = Field(..., min_length=1, max_length=1000, description="Current technical skills")
    interests: str = Field(..., min_length=1, max_length=500, description="Career interests and goals")
    location: str = Field(..., min_length=1, max_length=200, description="Target location or job type")
    
    class Config:
        json_schema_extra = {
            "example": {
                "year": "3rd Year",
                "cgpa": "8.2",
                "skills": "Python, HTML, CSS, basic JavaScript, SQL",
                "interests": "web development, backend engineering",
                "location": "Bangalore, product-based companies"
            }
        }


class CareerPlanResponse(BaseModel):
    """
    Response model for the career plan generation endpoint.
    
    Returns the generated career guidance to the frontend.
    """
    success: bool = Field(..., description="Whether the request was successful")
    career_plan: str = Field(..., description="Generated career guidance text")
    query_id: Optional[int] = Field(None, description="Database ID of the stored query (if saved)")
    error: Optional[str] = Field(None, description="Error message if success is False")
    
    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "career_plan": "OVERVIEW:\n...",
                "query_id": 42,
                "error": None
            }
        }


class StudentQueryResponse(BaseModel):
    """
    Response model for retrieving stored queries.
    
    Used for admin/analytics endpoints (future feature).
    """
    id: int
    year_of_study: str
    cgpa: str
    skills: str
    interests: str
    target_location: str
    career_plan: str
    created_at: datetime
    
    class Config:
        from_attributes = True


class HealthCheckResponse(BaseModel):
    """
    Response model for health check endpoint.
    """
    status: str
    message: str
