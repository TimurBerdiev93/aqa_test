from requests import Response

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
            headers={
                "Accept": "application/json",
                "Authorization": f"Bearer {self.token}"
            },
            timeout=(3, 10)
        )





