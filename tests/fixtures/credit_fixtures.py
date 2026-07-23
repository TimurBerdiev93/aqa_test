import pytest

from src.clients.http_client import HttpClient
from src.services.credit_service import CreditService


@pytest.fixture
def credit_service(http_client: HttpClient, credit_token: str) -> CreditService:
    return CreditService(client=http_client, token=credit_token)
