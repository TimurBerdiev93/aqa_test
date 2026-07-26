from http import HTTPStatus

import pytest
from src.clients.http_client import HttpClient
from src.models.admin.admin_models import AdminRequest, AdminResponse
from src.models.auth_models import LoginResponse
from src.services.admin_service import AdminService
from src.services.auth_service import AuthService
from src.steps.auth_steps import AuthSteps


@pytest.fixture
def auth_service(http_client: HttpClient) -> AuthService:
    return AuthService(http_client)


@pytest.fixture
def auth_steps(auth_service: AuthService) -> AuthSteps:
    return AuthSteps(auth_service)


@pytest.fixture
def admin_token(auth_service: AuthService) -> str:
    response = auth_service.login(
        {
            "username": "admin",
            "password": "123456"
        }
    )
    assert response.status_code == HTTPStatus.OK

    data = LoginResponse.model_validate(response.json())
    return data.token


CREDIT_USER_PASSWORD = "Pass!1word"
USER_PASSWORD = "Pass!1word"


@pytest.fixture
def created_user(admin_service: AdminService, unique_user_username: str) -> AdminResponse:
    payload = AdminRequest(
        username=unique_user_username,
        password=USER_PASSWORD,
        role="ROLE_USER"
    )

    response = admin_service.create_user(payload)

    assert response.status_code == HTTPStatus.OK

    return AdminResponse.model_validate(response.json())


@pytest.fixture
def user_token(auth_service: AuthService, created_user: AdminResponse) -> str:
    login = auth_service.login({
        "username": created_user.username,
        "password": USER_PASSWORD
    })

    assert login.status_code == HTTPStatus.OK

    data = LoginResponse.model_validate(login.json())
    return data.token


@pytest.fixture
def created_credit_user(admin_service: AdminService, unique_credit_username: str) -> AdminResponse:
    payload = AdminRequest(
        username=unique_credit_username,
        password=CREDIT_USER_PASSWORD,
        role="ROLE_CREDIT_SECRET"
    )

    response = admin_service.create_user(payload)

    assert response.status_code == HTTPStatus.OK, response.text

    return AdminResponse.model_validate(response.json())


@pytest.fixture
def credit_token(auth_service: AuthService, created_credit_user: AdminResponse) -> str:
    login = auth_service.login({
        "username": created_credit_user.username,
        "password": CREDIT_USER_PASSWORD
    })

    assert login.status_code == HTTPStatus.OK, login.text

    data = LoginResponse.model_validate(login.json())

    return data.token
