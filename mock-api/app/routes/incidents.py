from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.models import Incident
from app.db.session import SessionLocal
from app.schemas.incident import IncidentResponse

router = APIRouter(prefix="/incidents", tags=["incidents"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/today", response_model=list[IncidentResponse])
def get_today_incidents(
    db: Session = Depends(get_db),
):
    incidents = db.query(Incident).all()

    return incidents