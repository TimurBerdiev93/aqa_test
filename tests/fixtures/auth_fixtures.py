from http import HTTPStatus

import pytest
from src.clients.http_client import HttpClient
from src.models.admin.admin_models import AdminRequest
from src.models.auth_models import LoginResponse
from src.services.admin_service import AdminService
from src.services.auth_service import AuthService


@pytest.fixture
def auth_service(http_client: HttpClient) -> AuthService:
    return AuthService(http_client)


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


@pytest.fixture
def user_token(auth_service: AuthService, admin_service: AdminService, unique_admin_username: str) -> str:
    payload = AdminRequest(
        username=unique_admin_username,
        password="Pass!1word",
        role="ROLE_USER"
    )
    response = admin_service.create_user(payload)

    assert response.status_code == HTTPStatus.OK

    login = auth_service.login({
        "username": unique_admin_username,
        "password": payload.password
    })

    assert login.status_code == HTTPStatus.OK

    data = LoginResponse.model_validate(login.json())
    return data.token


@pytest.fixture
def credit_token(auth_service: AuthService, admin_service: AdminService, unique_credit_username: str) -> str:
    payload = AdminRequest(
        username=unique_credit_username,
        password="Pass!1word",
        role="ROLE_CREDIT_SECRET"
    )
    response = admin_service.create_user(payload)

    assert response.status_code == HTTPStatus.OK

    login = auth_service.login({
        "username": unique_credit_username,
        "password": payload.password
    })

    assert login.status_code == HTTPStatus.OK

    data = LoginResponse.model_validate(login.json())
    return data.token

