import uuid

import pytest

from src.clients.http_client import HttpClient
from src.services.admin_service import AdminService
from src.steps.admin_steps import AdminSteps


@pytest.fixture
def admin_service(http_client: HttpClient, admin_token: str) -> AdminService:
    return AdminService(client=http_client, token=admin_token)


@pytest.fixture
def user_service(http_client: HttpClient, user_token: str) -> AdminService:
    return AdminService(client=http_client, token=user_token)


@pytest.fixture
def user_steps(user_service: AdminService) -> AdminSteps:
    return AdminSteps(user_service)


@pytest.fixture
def unique_user_username() -> str:
    username = f"User{uuid.uuid4().hex[:5]}"
    return username


@pytest.fixture
def unique_credit_username() -> str:
    username = f"Credit{uuid.uuid4().hex[:5]}"
    return username


@pytest.fixture
def admin_steps(admin_service: AdminService) -> AdminSteps:
    return AdminSteps(admin_service)