from src.models.admin.admin_models import AdminRequest, AdminResponse
from http import HTTPStatus


class TestCreateUser:
    def test_create_user_valid(self, admin_service, unique_admin_username):
        payload = AdminRequest(
            username=unique_admin_username,
            password="Pass!word1",
            role="ROLE_USER"
        )

        response = admin_service.create_user(payload)

        assert response.status_code == HTTPStatus.OK

        data_admin = AdminResponse.model_validate(response.json())

        assert data_admin.id > 0
        assert data_admin.role == payload.role
        assert data_admin.username == payload.username
        assert data_admin.password != payload.password
        assert len(data_admin.password) > 0
