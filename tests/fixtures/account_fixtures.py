import pytest

from src.clients.http_client import HttpClient
from src.services.account_service import AccountService


@pytest.fixture
def account_service(http_client: HttpClient, user_token: str) -> AccountService:
    return AccountService(client=http_client, token=user_token)