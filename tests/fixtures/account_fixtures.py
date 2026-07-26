import pytest

from src.clients.http_client import HttpClient
from src.services.account_service import AccountService
from src.models.account.account_models_create import AccountResponse

from src.steps.account_steps import AccountSteps


@pytest.fixture
def account_service(http_client: HttpClient, user_token: str) -> AccountService:
    return AccountService(client=http_client, token=user_token)


@pytest.fixture
def account_steps(account_service: AccountService) -> AccountSteps:
    return AccountSteps(account_service)


@pytest.fixture
def credit_account_service(http_client: HttpClient, credit_token: str) -> AccountService:
    return AccountService(client=http_client, token=credit_token)


@pytest.fixture
def credit_account_steps(credit_account_service: AccountService) -> AccountSteps:
    return AccountSteps(credit_account_service)


@pytest.fixture
def created_credit_account(credit_account_steps: AccountSteps) -> AccountResponse:
    return credit_account_steps.create_account()


@pytest.fixture
def invalid_account_service(http_client: HttpClient) -> AccountService:
    return AccountService(client=http_client, token="12345")


@pytest.fixture
def invalid_account_steps(invalid_account_service: AccountService) -> AccountSteps:
    return AccountSteps(invalid_account_service)



