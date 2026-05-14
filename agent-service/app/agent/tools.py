from langchain.tools import tool

from app.core.logging import logger
from app.services.mock_api_client import mock_api_client


@tool
def get_order_status(order_id: int) -> dict:
    """
    Get the status of an order by ID.
    """

    logger.info(
        "tool_called",
        tool="get_order_status",
        order_id=order_id,
    )

    return mock_api_client.get_order(order_id)


@tool
def get_ticket(ticket_id: int) -> dict:
    """
    Get ticket information by ID.
    """

    logger.info(
        "tool_called",
        tool="get_ticket",
        ticket_id=ticket_id,
    )

    return mock_api_client.get_ticket(ticket_id)


@tool
def escalate_ticket(
    ticket_id: int,
    target_team: str,
) -> dict:
    """
    Escalate a ticket to another team.
    """

    logger.info(
        "tool_called",
        tool="escalate_ticket",
        ticket_id=ticket_id,
        target_team=target_team,
    )

    return mock_api_client.escalate_ticket(
        ticket_id,
        target_team,
    )


@tool
def get_today_incidents() -> list[dict]:
    """
    Get today's operational incidents.
    """

    logger.info(
        "tool_called",
        tool="get_today_incidents",
    )

    return mock_api_client.get_incidents()


TOOLS = [
    get_order_status,
    get_ticket,
    escalate_ticket,
    get_today_incidents,
]