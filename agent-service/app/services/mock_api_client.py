import httpx

from app.core.config import settings


class MockAPIClient:

    def __init__(self):
        self.base_url = settings.mock_api_url

    def get_order(self, order_id: int) -> dict:
        
        try:
            response = httpx.get(
                f"{self.base_url}/orders/{order_id}"
            )
            
            response.raise_for_status()

            return response.json()
        
        except httpx.HTTPError as exc:

            logger.error(
                "mock_api_error",
                endpoint="orders",
                error=str(exc),
            )

            raise ExternalAPIError(
                "Failed to fetch order"
            )

    def get_ticket(self, ticket_id: int) -> dict:
        response = httpx.get(
            f"{self.base_url}/tickets/{ticket_id}"
        )

        response.raise_for_status()

        return response.json()

    def escalate_ticket(
        self,
        ticket_id: int,
        target_team: str,
    ) -> dict:
        response = httpx.post(
            f"{self.base_url}/tickets/escalate",
            json={
                "ticket_id": ticket_id,
                "target_team": target_team,
            },
        )

        response.raise_for_status()

        return response.json()

    def get_incidents(self) -> list[dict]:
        response = httpx.get(
            f"{self.base_url}/incidents/today"
        )

        response.raise_for_status()

        return response.json()


mock_api_client = MockAPIClient()