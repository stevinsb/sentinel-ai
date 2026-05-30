from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from routers import metrics, incidents
from models import User
from schemas import UserCreate, Token
from auth import hash_password, verify_password, create_token

Base.metadata.create_all(bind=engine)

app = FastAPI(title="SentinelAI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(metrics.router, prefix="/api/metrics", tags=["metrics"])
app.include_router(incidents.router, prefix="/api/incidents", tags=["incidents"])

@app.get("/")
def health_check():
    return {"status": "SentinelAI is running"}

@app.post("/api/register", tags=["auth"])
def register(user: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == user.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    new_user = User(
        email=user.email,
        hashed_password=hash_password(user.password)
    )
    db.add(new_user)
    db.commit()
    return {"message": "User created successfully"}

@app.post("/api/login", response_model=Token, tags=["auth"])
def login(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    token = create_token({"sub": db_user.email})
    return {"access_token": token, "token_type": "bearer"}

@app.post("/api/simulate-incident", tags=["test"])
def simulate_incident(db: Session = Depends(get_db)):
    from agents.orchestrator import run_analysis
    from models import Incident
    import json

    fake_data = {
        "cpu": 97.5,
        "ram": 93.2,
        "disk": 80.0
    }

    # Create incident
    incident = Incident(
        title=f"SIMULATED — CPU {fake_data['cpu']}% RAM {fake_data['ram']}%",
        severity="critical",
        status="open",
        description=f"Simulated incident for testing\nCPU: {fake_data['cpu']}% | RAM: {fake_data['ram']}%"
    )
    db.add(incident)
    db.commit()
    db.refresh(incident)

    # Run full AI pipeline
    result = run_analysis(fake_data)

    # Update incident with AI analysis
    incident.ai_root_cause = result["root_cause"]
    incident.ai_solutions = json.dumps(result["solutions"])
    db.commit()

    return {
        "status": "success",
        "incident_id": incident.id,
        "root_cause": result["root_cause"][:200],
        "telegram_sent": True
    }