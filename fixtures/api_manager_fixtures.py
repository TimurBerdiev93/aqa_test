import pytest

from src.clients.http_client import HttpClient
from src.services.account_service import AccountService
from src.services.admin_service import AdminService
from src.services.auth_service import AuthService
from src.services.credit_service import CreditService
from src.steps.account_steps import AccountSteps
from src.steps.admin_steps import AdminSteps
from src.steps.api_manager import ApiManager
from src.steps.auth_steps import AuthSteps
from src.steps.credit_steps import CreditSteps


INVALID_TOKEN = "123456"


def builder_api_manager(client: HttpClient, token: str | None) -> ApiManager:
    auth_service = AuthService(client=client)
    admin_service = AdminService(client=client, token=token)
    account_service = AccountService(client=client, token=token)
    credit_service = CreditService(client=client, token=token)

    return ApiManager(
        auth_steps=AuthSteps(auth_service),
        admin_steps=AdminSteps(admin_service),
        account_steps=AccountSteps(account_service),
        credit_steps=CreditSteps(credit_service)
    )


@pytest.fixture
def api_manager(http_client: HttpClient, user_token: str) -> ApiManager:
    return builder_api_manager(client=http_client, token=user_token)


@pytest.fixture
def admin_api_manager(http_client: HttpClient, admin_token: str) -> ApiManager:
    return builder_api_manager(client=http_client, token=admin_token)


@pytest.fixture
def credit_api_manager(http_client: HttpClient, credit_token: str) -> ApiManager:
    return builder_api_manager(client=http_client, token=credit_token)


@pytest.fixture
def invalid_token_api_manager(http_client: HttpClient) -> ApiManager:
    return builder_api_manager(client=http_client, token=INVALID_TOKEN)


@pytest.fixture
def auth_api_manager(http_client: HttpClient) -> ApiManager:
    return builder_api_manager(client=http_client, token=None)

