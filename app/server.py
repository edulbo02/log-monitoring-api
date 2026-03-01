from fastapi import FastAPI, Header, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app.models import Log
from app.auth import verify_token
from datetime import datetime
from typing import List, Dict

app = FastAPI()

Base.metadata.create_all(bind=engine)

# Helper para DB
def get_db():
    return SessionLocal()

@app.post("/logs")
def receive_logs(logs: list, Authorization: str = Header(None)):

    if not verify_token(Authorization):
        raise HTTPException(status_code=401, detail={"error": "Quién sos, bro?"})

    db: Session = get_db()

    saved_logs = []

    for log in logs:
        new_log = Log(
            timestamp=datetime.fromisoformat(log["timestamp"]),
            service=log["service"],
            severity=log["severity"],
            message=log["message"]
        )
        db.add(new_log)
        saved_logs.append(log)

    db.commit()

    return {"status": "logs guardados", "cantidad": len(saved_logs)}


@app.get("/logs")
def get_logs(
    timestamp_start: str = None,
    timestamp_end: str = None,
    received_at_start: str = None,
    received_at_end: str = None
):
    db: Session = get_db()
    query = db.query(Log)

    if timestamp_start:
        query = query.filter(Log.timestamp >= datetime.fromisoformat(timestamp_start))
    if timestamp_end:
        query = query.filter(Log.timestamp <= datetime.fromisoformat(timestamp_end))
    if received_at_start:
        query = query.filter(Log.received_at >= datetime.fromisoformat(received_at_start))
    if received_at_end:
        query = query.filter(Log.received_at <= datetime.fromisoformat(received_at_end))

    results = query.all()

    return [
        {
            "timestamp": log.timestamp,
            "service": log.service,
            "severity": log.severity,
            "message": log.message,
            "received_at": log.received_at
        }
        for log in results
    ]