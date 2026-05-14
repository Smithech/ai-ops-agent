from pydantic import BaseModel


class OrderResponse(BaseModel):
    id: int
    customer_name: str
    status: str
    eta: str

    model_config = {
        "from_attributes": True,
    }