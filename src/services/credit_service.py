from requests import Response
from src.clients.http_client import HttpClient
from src.models.credit.credit_models import CreditRequest


class CreditService:
    def __init__(self, client: HttpClient, token: str) -> None:
        self.client = client
        self.token = token

    def create_credit(self, credit_data: CreditRequest | dict) -> Response:
        return self.client.post(
            path="/api/credit/request",
            data=credit_data,
            headers={
                "Accept": "application/json",
                "Authorization": f"Bearer {self.token}"
            },
            timeout=(3, 10)
        )





