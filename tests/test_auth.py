import pytest

from src.models.auth_models import LoginRequest
from src.steps.api_manager import ApiManager
from src.models.user_role import UserRole
from src.test_data.auth_cases import (
    LoginErrorCase,
    EMPTY_LOGIN_FIELD_CASES,
    INVALID_CREDENTIAL_CASES,
    MISSING_LOGIN_FIELD_CASES,
    INVALID_LOGIN_FIELD_TYPE_CASES
)



pytestmark = [
    pytest.mark.regression,
    pytest.mark.auth,
]


class TestLogin:
    @pytest.mark.smoke
    @pytest.mark.positive
    def test_login_valid(
            self,
            auth_api_manager: ApiManager,
            admin_login_request: LoginRequest
    ) -> None:
        login_response = auth_api_manager.auth_steps.auth_login_valid(
            username=admin_login_request.username,
            password=admin_login_request.password
        )

        assert login_response.token
        assert login_response.user.username == admin_login_request.username
        assert login_response.user.role == UserRole.ADMIN

    # Неверные credentials
    @pytest.mark.parametrize(
        "case",
        INVALID_CREDENTIAL_CASES,
        ids=lambda case: case.case_id
    )
    @pytest.mark.negative
    def test_login_invalid_credentials(
            self,
            auth_api_manager: ApiManager,
            case: LoginErrorCase
    ) -> None:
        error_response = auth_api_manager.auth_steps.auth_login_invalid(
            payload=case.payload
        )

        assert error_response.error == case.expected_error

    # Block: Login request validation
    @pytest.mark.parametrize(
        "case",
        EMPTY_LOGIN_FIELD_CASES,
        ids=lambda case: case.case_id
    )
    @pytest.mark.negative
    def test_login_empty_fields(
            self,
            auth_api_manager: ApiManager,
            case: LoginErrorCase
    ) -> None:
        error_response = auth_api_manager.auth_steps.auth_login_invalid_payload(
            payload=case.payload
        )

        assert error_response.error == case.expected_error

    @pytest.mark.negative
    @pytest.mark.parametrize(
        "case",
        MISSING_LOGIN_FIELD_CASES,
        ids=lambda case: case.case_id
    )
    def test_login_missing_required_fields(
            self,
            auth_api_manager: ApiManager,
            case: LoginErrorCase
    ) -> None:
        error_response = auth_api_manager.auth_steps.auth_login_invalid_payload(
            payload=case.payload
        )

        assert error_response.error == case.expected_error

    @pytest.mark.negative
    @pytest.mark.parametrize(
        "case",
        INVALID_LOGIN_FIELD_TYPE_CASES,
        ids=lambda case: case.case_id
    )
    def test_login_invalid_field_types(
            self,
            auth_api_manager: ApiManager,
            case: LoginErrorCase
    ) -> None:
        error_response = auth_api_manager.auth_steps.auth_login_invalid_payload(
            payload=case.payload
        )

        assert error_response.error == case.expected_error
