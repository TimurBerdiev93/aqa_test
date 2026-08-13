import pytest

from src.clients.http_client import HttpClient
from src.factories.api_manager_factory import build_api_manager
from src.steps.api_manager import ApiManager
from src.test_data.account_data import INVALID_TOKEN


@pytest.fixture
def auth_api_manager(
    http_client: HttpClient,
) -> ApiManager:
    return build_api_manager(
        client=http_client,
        token=None,
    )


@pytest.fixture
def admin_api_manager(
    http_client: HttpClient,
    admin_token: str,
) -> ApiManager:
    return build_api_manager(
        client=http_client,
        token=admin_token,
    )


@pytest.fixture
def api_manager(
    http_client: HttpClient,
    user_token: str,
) -> ApiManager:
    return build_api_manager(
        client=http_client,
        token=user_token,
    )


@pytest.fixture
def credit_api_manager(
    http_client: HttpClient,
    credit_token: str,
) -> ApiManager:
    return build_api_manager(
        client=http_client,
        token=credit_token,
    )


@pytest.fixture
def invalid_token_api_manager(
    http_client: HttpClient,
) -> ApiManager:
    return build_api_manager(
        client=http_client,
        token=INVALID_TOKEN,
    )
