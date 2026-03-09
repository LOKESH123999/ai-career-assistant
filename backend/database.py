"""
Database Configuration Module

Sets up SQLAlchemy connection and session management for SQLite.
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# SQLite database file path
# Using relative path - database will be created in backend folder
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./career_assistant.db")

# Create SQLAlchemy engine
# connect_args needed for SQLite to work properly with multiple threads
create_engine_args = {}
if DATABASE_URL.startswith("sqlite"):
    create_engine_args["connect_args"] = {"check_same_thread": False}

engine = create_engine(DATABASE_URL, **create_engine_args)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for declarative models
Base = declarative_base()


def get_db():
    """
    Dependency function to get database session.
    Use with FastAPI's Depends() to automatically close sessions.
    
    Yields:
        SQLAlchemy Session object
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """
    Initialize the database by creating all tables.
    Call this once when starting the application.
    """
    Base.metadata.create_all(bind=engine)
