import uuid

import pytest

from src.clients.http_client import HttpClient
from src.services.admin_service import AdminService


@pytest.fixture
def admin_service(http_client: HttpClient, admin_token: str) -> AdminService:
    return AdminService(client=http_client, token=admin_token)


@pytest.fixture
def unique_admin_username() -> str:
    username = f"Admin{uuid.uuid4().hex[:5]}"
    return username


@pytest.fixture
def unique_credit_username() -> str:
    username = f"Admin{uuid.uuid4().hex[:5]}"
    return username