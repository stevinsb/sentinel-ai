from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class MetricIn(BaseModel):
    cpu: float
    ram: float
    disk: float

class MetricOut(BaseModel):
    id: int
    cpu: float
    ram: float
    disk: float
    timestamp: datetime

    class Config:
        from_attributes = True

class IncidentOut(BaseModel):
    id: int
    title: str
    severity: str
    status: str
    description: str
    ai_root_cause: Optional[str] = None
    ai_solutions: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True

class UserCreate(BaseModel):
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str