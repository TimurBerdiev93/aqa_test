import pytest

from src.config import settings
from src.models.admin.admin_models import AdminResponse
from src.models.auth_models import LoginRequest
from src.steps.api_manager import ApiManager
from src.test_data.admin_data import (
    CREDIT_USER_PASSWORD,
    USER_PASSWORD,
)


@pytest.fixture
def admin_login_request() -> LoginRequest:
    return LoginRequest(
        username=settings.admin_username,
        password=settings.admin_password.get_secret_value(),
    )


@pytest.fixture
def admin_token(
    auth_api_manager: ApiManager,
    admin_login_request: LoginRequest,
) -> str:
    login_response = auth_api_manager.auth_steps.login(
        request=admin_login_request,
    )

    return login_response.token


@pytest.fixture
def user_token(
    auth_api_manager: ApiManager,
    created_user: AdminResponse,
) -> str:
    login_response = auth_api_manager.auth_steps.login(
        request=LoginRequest(
            username=created_user.username,
            password=USER_PASSWORD,
        ),
    )

    return login_response.token


@pytest.fixture
def credit_token(
    auth_api_manager: ApiManager,
    created_credit_user: AdminResponse,
) -> str:
    login_response = auth_api_manager.auth_steps.login(
        request=LoginRequest(
            username=created_credit_user.username,
            password=CREDIT_USER_PASSWORD,
        ),
    )

    return login_response.token
