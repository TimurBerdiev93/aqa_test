from requests import Response

from src.clients.build_headers import BuildHeaders
from src.clients.http_client import HttpClient
from src.models.admin.admin_models import AdminRequest


class AdminService:
    def __init__(self, client: HttpClient, token: str) -> None:
        self.client = client
        self.token = token

    def create_user(self, admin_data: AdminRequest | dict) -> Response:
        return self.client.post(
            path="/api/admin/create",
            data=admin_data,
            headers=BuildHeaders.build(self.token)
        )





