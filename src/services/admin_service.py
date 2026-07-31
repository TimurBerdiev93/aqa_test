from requests import Response

from src.clients.build_headers import BuildHeaders
from src.clients.http_client import HttpClient
from src.models.admin.admin_models import AdminRequest


class AdminService:
    def __init__(
        self,
        client: HttpClient,
        token: str | None,
    ) -> None:
        self.client = client
        self.token = token

    def create_user(
        self,
        admin_data: AdminRequest | dict[str, object],
    ) -> Response:
        return self.client.post(
            path="/api/admin/create",
            data=admin_data,
            headers=BuildHeaders.build(self.token),
        )

    def get_all_users(self) -> Response:
        return self.client.get(
            path="/api/admin/users",
            headers=BuildHeaders.build(self.token),
        )

    def delete_all_users(self) -> Response:
        return self.client.delete(
            path="/api/admin/users",
            headers=BuildHeaders.build(self.token),
        )

    def delete_user_by_id(
        self,
        user_id: int,
    ) -> Response:
        return self.client.delete(
            path=f"/api/admin/users/{user_id}",
            headers=BuildHeaders.build(self.token),
        )
