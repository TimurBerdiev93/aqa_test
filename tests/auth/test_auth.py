import pytest

from src.models.auth_models import LoginRequest, LoginResponse, LoginErrorResponse
from http import HTTPStatus


class TestLogin:
    def test_login_valid(self, auth_service):
        login_request = LoginRequest(
            username="admin",
            password="123456"
        )
        response = auth_service.login(login_request)

        assert response.status_code == HTTPStatus.OK

        data = LoginResponse.model_validate(response.json())

        assert data.token
        assert data.user.username == login_request.username
        assert data.user.role == "ROLE_ADMIN"

    # Неверные credentials
    @pytest.mark.parametrize(
        "username, password",
        [
            ("admin", "Pas!sword"),
            ("admin1", "Pas1!sword"),
            ("user", "123456")
        ]
    )
    def test_login_invalid_credentials(self, auth_service, username, password):
        login_request = LoginRequest(
            username=username,
            password=password
        )

        response = auth_service.login(login_request)
        assert response.status_code == HTTPStatus.UNAUTHORIZED

        error = LoginErrorResponse.model_validate(response.json())
        assert error.error == "Invalid credentials"

    # Block: Login request validation
    @pytest.mark.parametrize(
        "username, password, expected_error",
        [
            ("admin", "", 'The key "password" must be a non-empty string.'),
            ("", "123456", 'The key "username" must be a non-empty string.'),
            ("", "", 'The key "username" must be a non-empty string.')
        ]
    )
    def test_login_empty_fields(self, auth_service, username, password, expected_error):
        payload = {
            "username": username,
            "password": password
        }

        response = auth_service.login(payload)
        assert response.status_code == HTTPStatus.BAD_REQUEST

        error = LoginErrorResponse.model_validate(response.json())
        assert error.error == expected_error

    @pytest.mark.parametrize(
        "payload",
        [
            {"username": "admin"},
            {"password": "123456"},
            {}
        ]
    )
    def test_login_missing_required_fields(self, auth_service, payload):
        response = auth_service.login(payload)
        assert response.status_code == HTTPStatus.BAD_REQUEST

        error = LoginErrorResponse.model_validate(response.json())
        assert error.error == "Missing username or password"

    @pytest.mark.parametrize(
        "username, password, expected_error",
        [
            ("admin", 123456, 'The key "password" must be a non-empty string.'),
            ("admin", None, 'The key "password" must be a non-empty string.'),
            (123, "123456", 'The key "username" must be a non-empty string.'),
        ]
    )
    def test_login_invalid_field_types(self, auth_service, username, password, expected_error):
        payload = {
            "username": username,
            "password": password
        }

        response = auth_service.login(payload)
        assert response.status_code == HTTPStatus.BAD_REQUEST

        error = LoginErrorResponse.model_validate(response.json())
        assert error.error == expected_error


