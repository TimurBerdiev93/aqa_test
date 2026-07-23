from requests import Response
from src.clients.http_client import HttpClient


class AccountService:
    def __init__(self, client: HttpClient, token: str) -> None:
        self.client = client
        self.token = token

    def create_account(self) -> Response:
        return self.client.post(
            path="/api/account/create",
            headers={
                "Accept": "application/json",
                "Authorization": f"Bearer {self.token}"
            },
            timeout=(3, 10)
        )





