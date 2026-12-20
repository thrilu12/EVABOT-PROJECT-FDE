import time
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.orm import Session
from pydantic import BaseModel, ConfigDict
from app.database import get_db



class HealthResponse(BaseModel):
    status: str
    database: str
    uptime_seconds: float

router = APIRouter(tags=["Health"])
START_TIME = time.time()


@router.get("/health", response_model=HealthResponse)
def health_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        db_status = "connected"
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Database connection failed: {exc}",
        )
    return HealthResponse(
        status="ok",
        database=db_status,
        uptime_seconds=round(time.time() - START_TIME, 2),
    )
