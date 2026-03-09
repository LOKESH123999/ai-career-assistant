"""
Database Models Module

Defines SQLAlchemy ORM models for storing student queries and career plans.
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Float
from sqlalchemy.sql import func
from database import Base


class StudentQuery(Base):
    """
    Model to store student profile queries and generated career plans.
    
    This allows us to:
    - Track usage analytics
    - Review and improve prompts based on outputs
    - Cache/reuse plans for similar profiles (future feature)
    """
    
    __tablename__ = "student_queries"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # Student profile fields
    year_of_study = Column(String(50), nullable=False)
    cgpa = Column(String(20), nullable=False)
    skills = Column(Text, nullable=False)
    interests = Column(Text, nullable=False)
    target_location = Column(String(200), nullable=False)
    
    # Generated response
    career_plan = Column(Text, nullable=False)
    
    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<StudentQuery(id={self.id}, year='{self.year_of_study}', cgpa='{self.cgpa}')>"
