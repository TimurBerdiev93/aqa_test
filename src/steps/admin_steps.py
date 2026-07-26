from src.models.error.error_models import ErrorResponse
from src.services.admin_service import AdminService
from src.models.admin.admin_models import AdminRequest, AdminResponse
from src.models.admin.admin_models_users import UserListResponse
from http import HTTPStatus


class AdminSteps:
    def __init__(self, admin_service: AdminService) -> None:
        self.admin_service = admin_service

    def create_user(self, username: str, password: str, role: str) -> AdminResponse:
        payload = AdminRequest(
            username=username,
            password=password,
            role=role
        )

        response = self.admin_service.create_user(payload)

        assert response.status_code == HTTPStatus.OK, response.text

        return AdminResponse.model_validate(response.json())

    def get_all_users(self) -> UserListResponse:
        response = self.admin_service.get_all_users()
        assert response.status_code == HTTPStatus.OK

        data = UserListResponse.model_validate(response.json())

        return data

    def delete_all_users(self) -> None:
        response = self.admin_service.delete_all_users()
        assert response.status_code == HTTPStatus.OK, response.text

    def delete_user_by_id(self, user_id) -> None:
        response = self.admin_service.delete_user_by_id(user_id)

        assert response.status_code == HTTPStatus.OK, response.text

    def create_user_invalid(self, username: str, password: str, role: str) -> ErrorResponse:
        payload = AdminRequest(
            username=username,
            password=password,
            role=role
        )
        response = self.admin_service.create_user(payload)

        assert response.status_code == HTTPStatus.CONFLICT, response.text

        return ErrorResponse.model_validate(response.json())

    def get_all_users_invalid(self) -> ErrorResponse:
        response = self.admin_service.get_all_users()

        # Некорректный возврат кода с бека, вместо 403, возвращает 401 на ошибку Forbidden: Admin access required
        assert response.status_code == HTTPStatus.UNAUTHORIZED, response.text

        return ErrorResponse.model_validate(response.json())

    def delete_all_users_invalid(self) -> ErrorResponse:
        response = self.admin_service.delete_all_users()

        assert response.status_code == HTTPStatus.UNAUTHORIZED, response.text

        return ErrorResponse.model_validate(response.json())

    def delete_user_by_id_invalid(self, user_id: int) -> ErrorResponse:
        response = self.admin_service.delete_user_by_id(user_id)

        assert response.status_code == HTTPStatus.NOT_FOUND, response.text

        return ErrorResponse.model_validate(response.json())
