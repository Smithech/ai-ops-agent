from pydantic import BaseModel


class IncidentResponse(BaseModel):
    id: int
    service: str
    severity: str
    description: str

    model_config = {
        "from_attributes": True,
    }