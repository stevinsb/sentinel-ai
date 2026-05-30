from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from datetime import datetime
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)

class Incident(Base):
    __tablename__ = "incidents"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    severity = Column(String)
    status = Column(String, default="open")
    description = Column(Text)
    ai_root_cause = Column(Text, nullable=True)
    ai_solutions = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class MetricSnapshot(Base):
    __tablename__ = "metrics"
    id = Column(Integer, primary_key=True, index=True)
    cpu = Column(Float)
    ram = Column(Float)
    disk = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)