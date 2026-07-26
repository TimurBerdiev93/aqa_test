import pytest

from src.clients.http_client import HttpClient
from src.services.credit_service import CreditService
from src.steps.credit_steps import CreditSteps


@pytest.fixture
def credit_service(http_client: HttpClient, credit_token: str) -> CreditService:
    return CreditService(client=http_client, token=credit_token)


@pytest.fixture
def credit_steps(credit_service: CreditService) -> CreditSteps:
    return CreditSteps(credit_service)


@pytest.fixture
def user_credit_service(http_client: HttpClient, user_token: str) -> CreditService:
    return CreditService(client=http_client, token=user_token)


@pytest.fixture
def user_credit_steps(user_credit_service: CreditService) -> CreditSteps:
    return CreditSteps(user_credit_service)