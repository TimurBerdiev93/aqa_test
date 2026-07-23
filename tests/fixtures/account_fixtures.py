import pytest

from src.clients.http_client import HttpClient
from src.services.account_service import AccountService
from src.models.account.account_models import AccountResponse
from http import HTTPStatus


@pytest.fixture
def account_service(http_client: HttpClient, user_token: str) -> AccountService:
    return AccountService(client=http_client, token=user_token)


@pytest.fixture
def created_account(account_service: AccountService) -> AccountResponse:
    response = account_service.create_account()

    assert response.status_code == HTTPStatus.CREATED

    return AccountResponse.model_validate(response.json())


@pytest.fixture
def created_credit_account(http_client: HttpClient, credit_token) -> AccountResponse:
    service = AccountService(client=http_client, token=credit_token)

    response = service.create_account()

    assert response.status_code == HTTPStatus.CREATED

    return AccountResponse.model_validate(response.json())

