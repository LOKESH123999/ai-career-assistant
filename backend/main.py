"""
Main FastAPI Application

Entry point for the AI Career Assistant backend.
Defines API routes and application setup.
"""

import os
from dotenv import load_dotenv
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

# Load environment variables from .env file
# This must happen before other imports that might use env vars
load_dotenv()

# Import local modules
from database import init_db, get_db
from models import StudentQuery
from schemas import (
    CareerPlanRequest,
    CareerPlanResponse,
    HealthCheckResponse
)
from llm_client import get_llm_client, LLMClient
from prompts import SYSTEM_PROMPT, build_user_prompt

# Initialize FastAPI app
app = FastAPI(
    title="AI Career Assistant API",
    description="Backend API for AI-powered career guidance for B.Tech students",
    version="1.0.0"
)

# CORS configuration - allow frontend to communicate with backend
# In production, replace "*" with your actual frontend domain
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins (configure for production)
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)


@app.on_event("startup")
async def startup_event():
    """
    Initialize database tables on application startup.
    """
    init_db()


@app.get("/", response_model=HealthCheckResponse)
async def root():
    """
    Root endpoint - basic API info.
    
    Returns:
        HealthCheckResponse with API status
    """
    return HealthCheckResponse(
        status="ok",
        message="AI Career Assistant API is running. Visit /docs for API documentation."
    )


@app.get("/health", response_model=HealthCheckResponse)
async def health_check():
    """
    Health check endpoint for monitoring.
    
    Returns:
        HealthCheckResponse indicating API is healthy
    """
    return HealthCheckResponse(
        status="healthy",
        message="API is operational"
    )


@app.post("/api/career-plan", response_model=CareerPlanResponse)
async def generate_career_plan(
    request: CareerPlanRequest,
    db: Session = Depends(get_db)
):
    """
    Generate personalized career plan based on student profile.
    
    This endpoint:
    1. Validates the incoming student profile data
    2. Builds the LLM prompt
    3. Calls the external LLM API
    4. Stores the query and response in database
    5. Returns the career plan to the frontend
    
    Args:
        request: CareerPlanRequest with student profile
        db: Database session (auto-injected)
    
    Returns:
        CareerPlanResponse with generated career guidance
    
    Raises:
        HTTPException: If LLM API call fails or other errors occur
    """
    try:
        # Build the user prompt with student profile
        user_prompt = build_user_prompt(
            year=request.year,
            cgpa=request.cgpa,
            skills=request.skills,
            interests=request.interests,
            location=request.location
        )
        
        # Initialize LLM client
        llm_client = get_llm_client()
        
        # Call LLM API to generate career plan
        career_plan_text = llm_client.generate_career_plan(
            system_prompt=SYSTEM_PROMPT,
            user_prompt=user_prompt,
            temperature=0.7,
            max_tokens=2500
        )
        
        # Store query and response in database
        db_query = StudentQuery(
            year_of_study=request.year,
            cgpa=request.cgpa,
            skills=request.skills,
            interests=request.interests,
            target_location=request.location,
            career_plan=career_plan_text
        )
        db.add(db_query)
        db.commit()
        db.refresh(db_query)
        
        # Return successful response
        return CareerPlanResponse(
            success=True,
            career_plan=career_plan_text,
            query_id=db_query.id,
            error=None
        )
        
    except ValueError as e:
        # Handle configuration errors (e.g., missing API key)
        raise HTTPException(
            status_code=500,
            detail=f"Server configuration error: {str(e)}"
        )
        
    except Exception as e:
        # Handle LLM API errors and other exceptions
        # Log the error (in production, use proper logging)
        print(f"Error generating career plan: {str(e)}")
        
        return CareerPlanResponse(
            success=False,
            career_plan="",
            query_id=None,
            error=f"Failed to generate career plan: {str(e)}"
        )


@app.get("/api/test-llm", response_model=dict)
async def test_llm_connection():
    """
    Test endpoint to verify LLM API connection is working.
    
    Returns:
        Dict with connection test results
    """
    try:
        llm_client = get_llm_client()
        result = llm_client.test_connection()
        return result
    except Exception as e:
        return {
            "success": False,
            "message": f"Failed to initialize LLM client: {str(e)}"
        }


if __name__ == "__main__":
    import uvicorn
    
    # Get port from environment or use default
    port = int(os.getenv("PORT", 8000))
    host = os.getenv("HOST", "0.0.0.0")
    
    # Run the application
    uvicorn.run(app, host=host, port=port)
