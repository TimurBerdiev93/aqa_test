import pytest
from http import HTTPStatus


pytestmark = [
    pytest.mark.regression,
    pytest.mark.auth,
]


class TestLogin:
    @pytest.mark.smoke
    @pytest.mark.positive
    def test_login_valid(self, auth_steps):
        username = "admin"
        password = "123456"
        login_response = auth_steps.auth_login_valid(
            username=username,
            password=password
        )

        assert login_response.token is not None
        assert login_response.user.username == username
        assert login_response.user.role == "ROLE_ADMIN"

    # Неверные credentials
    @pytest.mark.negative
    @pytest.mark.parametrize(
        "username, password",
        [
            ("admin", "Pas!sword"),
            ("admin1", "Pas1!sword"),
            ("user", "123456")
        ]
    )
    def test_login_invalid_credentials(self, auth_steps, username, password):
        error_response = auth_steps.auth_login_invalid(
            username=username,
            password=password,
            expected_status=HTTPStatus.UNAUTHORIZED
        )

        assert error_response.error == "Invalid credentials"

    # Block: Login request validation
    @pytest.mark.negative
    @pytest.mark.parametrize(
        "username, password, expected_error",
        [
            ("admin", "", 'The key "password" must be a non-empty string.'),
            ("", "123456", 'The key "username" must be a non-empty string.'),
            ("", "", 'The key "username" must be a non-empty string.')
        ]
    )
    def test_login_empty_fields(self, auth_steps, username, password, expected_error):
        payload = {
            "username": username,
            "password": password
        }
        error_response = auth_steps.auth_login_invalid_payload(
            payload=payload,
        )
        assert error_response.error == expected_error

    @pytest.mark.negative
    @pytest.mark.parametrize(
        "payload",
        [
            {"username": "admin"},
            {"password": "123456"},
            {}
        ]
    )
    def test_login_missing_required_fields(self, auth_steps, payload):
        error_response = auth_steps.auth_login_invalid_payload(
            payload=payload
        )

        assert error_response.error == "Missing username or password"

    @pytest.mark.negative
    @pytest.mark.parametrize(
        "username, password, expected_error",
        [
            ("admin", 123456, 'The key "password" must be a non-empty string.'),
            ("admin", None, 'The key "password" must be a non-empty string.'),
            (123, "123456", 'The key "username" must be a non-empty string.'),
        ]
    )
    def test_login_invalid_field_types(self, auth_steps, username, password, expected_error):
        payload = {
            "username": username,
            "password": password
        }
        error_response = auth_steps.auth_login_invalid_payload(
            payload=payload
        )

        assert error_response.error == expected_error

