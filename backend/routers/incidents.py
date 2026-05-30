from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import Incident
from schemas import IncidentOut
from typing import List

router = APIRouter()

@router.get("/", response_model=List[IncidentOut])
def get_incidents(db: Session = Depends(get_db)):
    return db.query(Incident)\
             .order_by(Incident.created_at.desc())\
             .all()