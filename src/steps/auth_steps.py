from http import HTTPStatus
from src.models.auth_models import LoginRequest, LoginResponse
from src.models.error.error_models import ErrorResponse
from src.services.auth_service import AuthService


class AuthSteps:
    def __init__(self, auth_service: AuthService) -> None:
        self.auth_service = auth_service

    def auth_login_valid(self, username: str, password: str) -> LoginResponse:
        payload = LoginRequest(
            username=username,
            password=password
        )

        response = self.auth_service.login(payload)

        assert response.status_code == HTTPStatus.OK, response.text

        return LoginResponse.model_validate(response.json())

    def auth_login_invalid(self, username: str, password: str, expected_status: HTTPStatus) -> ErrorResponse:
        payload = LoginRequest(
            username=username,
            password=password
        )

        response = self.auth_service.login(payload)

        assert response.status_code == expected_status, response.text

        return ErrorResponse.model_validate(response.json())

    def auth_login_invalid_payload(self, payload: dict) -> ErrorResponse:
        response = self.auth_service.login(payload)

        assert response.status_code == HTTPStatus.BAD_REQUEST, response.text

        return ErrorResponse.model_validate(response.json())

