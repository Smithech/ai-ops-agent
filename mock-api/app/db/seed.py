from sqlalchemy.orm import Session

from app.db.models import Incident
from app.db.models import Order
from app.db.models import Ticket


def seed_database(db: Session) -> None:
    if db.query(Order).first():
        return

    orders = [
        Order(
            id=1001,
            customer_name="Alice",
            status="in_transit",
            eta="15 min",
        ),
        Order(
            id=1002,
            customer_name="Bob",
            status="delivered",
            eta="completed",
        ),
    ]

    tickets = [
        Ticket(
            id=501,
            title="Payment gateway timeout",
            status="open",
            assigned_team="support",
            escalated=False,
        ),
        Ticket(
            id=502,
            title="Refund issue",
            status="investigating",
            assigned_team="payments",
            escalated=False,
        ),
    ]

    incidents = [
        Incident(
            id=1,
            service="payments-api",
            severity="high",
            description="Latency spike detected",
        ),
        Incident(
            id=2,
            service="orders-api",
            severity="medium",
            description="Intermittent timeout",
        ),
    ]

    db.add_all(orders)
    db.add_all(tickets)
    db.add_all(incidents)

    db.commit()