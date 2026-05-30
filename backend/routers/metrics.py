from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.orm import Session
from database import get_db
from models import MetricSnapshot, Incident
from schemas import MetricIn, MetricOut
from anomaly_detector import detector
from typing import List
from datetime import datetime
import json

router = APIRouter()

def run_ai_analysis(incident_id: int, incident_data: dict, db_url: str):
    """Runs in background so API doesn't slow down"""
    try:
        from agents.orchestrator import run_analysis
        from database import SessionLocal
        result = run_analysis(incident_data)

        db = SessionLocal()
        incident = db.query(Incident).filter(Incident.id == incident_id).first()
        if incident:
            incident.ai_root_cause = result["root_cause"]
            incident.ai_solutions = json.dumps(result["solutions"])
            db.commit()
            print(f"[AI] Incident #{incident_id} updated with AI analysis")
        db.close()
    except Exception as e:
        print(f"[AI] Analysis failed: {e}")

@router.post("/", response_model=MetricOut)
def save_metric(
    metric: MetricIn,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    db_metric = MetricSnapshot(
        cpu=metric.cpu,
        ram=metric.ram,
        disk=metric.disk
    )
    db.add(db_metric)
    db.commit()
    db.refresh(db_metric)

    detector.add_reading(metric.cpu, metric.ram, metric.disk)

    if detector.is_anomaly(metric.cpu, metric.ram, metric.disk):
        score = detector.get_anomaly_score(metric.cpu, metric.ram, metric.disk)

        print(f"\n  🚨 ANOMALY DETECTED!")
        print(f"     CPU: {metric.cpu}%  RAM: {metric.ram}%  Disk: {metric.disk}%")

        incident = Incident(
            title=f"Anomaly detected — CPU {metric.cpu}% RAM {metric.ram}%",
            severity="critical",
            status="open",
            description=(
                f"Unusual pattern detected at {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC\n"
                f"CPU: {metric.cpu}% | RAM: {metric.ram}% | Disk: {metric.disk}%\n"
                f"Anomaly score: {score}"
            )
        )
        db.add(incident)
        db.commit()
        db.refresh(incident)
        print(f"  Incident #{incident.id} created")

        # Run AI analysis in background — doesn't slow down the API
        incident_data = {
            "cpu": metric.cpu,
            "ram": metric.ram,
            "disk": metric.disk
        }
        background_tasks.add_task(
            run_ai_analysis,
            incident.id,
            incident_data,
            ""
        )

    return db_metric

@router.get("/latest", response_model=List[MetricOut])
def get_latest_metrics(db: Session = Depends(get_db)):
    return db.query(MetricSnapshot)\
             .order_by(MetricSnapshot.timestamp.desc())\
             .limit(30).all()