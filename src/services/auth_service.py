from requests import Response

from src.clients.build_headers import BuildHeaders
from src.clients.http_client import HttpClient
from src.models.auth_models import LoginRequest


class AuthService:
    def __init__(
        self,
        client: HttpClient,
    ) -> None:
        self.client = client

    def login(
        self,
        login_data: LoginRequest | dict[str, object],
    ) -> Response:
        return self.client.post(
            path="/api/auth/token/login",
            data=login_data,
            headers=BuildHeaders.build(),
        )
