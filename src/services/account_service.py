from requests import Response

from src.clients.build_headers import BuildHeaders
from src.clients.http_client import HttpClient


class AccountService:
    def __init__(self, client: HttpClient, token: str) -> None:
        self.client = client
        self.token = token

    def create_account(self) -> Response:
        return self.client.post(
            path="/api/account/create",
            headers=BuildHeaders.build(self.token)
        )





