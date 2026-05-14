from pydantic import BaseModel


class TicketResponse(BaseModel):
    id: int
    title: str
    status: str
    assigned_team: str
    escalated: bool

    model_config = {
        "from_attributes": True,
    }


class EscalateTicketRequest(BaseModel):
    ticket_id: int
    target_team: str