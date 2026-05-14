from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.db.models import Ticket
from app.db.session import SessionLocal
from app.schemas.ticket import EscalateTicketRequest
from app.schemas.ticket import TicketResponse

router = APIRouter(prefix="/tickets", tags=["tickets"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/{ticket_id}", response_model=TicketResponse)
def get_ticket(
    ticket_id: int,
    db: Session = Depends(get_db),
):
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    return ticket


@router.post("/escalate", response_model=TicketResponse)
def escalate_ticket(
    payload: EscalateTicketRequest,
    db: Session = Depends(get_db),
):
    ticket = db.query(Ticket).filter(
        Ticket.id == payload.ticket_id
    ).first()

    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    ticket.assigned_team = payload.target_team
    ticket.escalated = True
    ticket.status = "escalated"

    db.commit()
    db.refresh(ticket)

    return ticket