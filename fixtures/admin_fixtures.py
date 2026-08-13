from collections.abc import Generator

import pytest

from src.generators.user_generator import generate_username
from src.models.admin.admin_models import AdminRequest, AdminResponse
from src.models.user_role import UserRole
from src.steps.api_manager import ApiManager
from src.test_data.admin_data import (
    CREDIT_USER_PASSWORD,
    USER_PASSWORD,
)


@pytest.fixture
def user_request_data() -> AdminRequest:
    return AdminRequest(
        username=generate_username(prefix="user"),
        password=USER_PASSWORD,
        role=UserRole.USER,
    )


@pytest.fixture
def credit_user_request_data() -> AdminRequest:
    return AdminRequest(
        username=generate_username(prefix="credit"),
        password=CREDIT_USER_PASSWORD,
        role=UserRole.CREDIT_SECRET,
    )


@pytest.fixture
def created_user(
    admin_api_manager: ApiManager,
    user_request_data: AdminRequest,
) -> Generator[AdminResponse, None, None]:
    user = admin_api_manager.admin_steps.create_user(
        request=user_request_data,
    )

    yield user

    admin_api_manager.admin_steps.delete_user_if_exists(user_id=user.id)


@pytest.fixture
def created_credit_user(
    admin_api_manager: ApiManager,
    credit_user_request_data: AdminRequest,
) -> Generator[AdminResponse, None, None]:
    user = admin_api_manager.admin_steps.create_user(
        request=credit_user_request_data,
    )

    yield user

    admin_api_manager.admin_steps.delete_user_if_exists(user_id=user.id)


@pytest.fixture
def duplicate_user_request_data(
    created_user: AdminResponse,
) -> AdminRequest:
    return AdminRequest(
        username=created_user.username,
        password=USER_PASSWORD,
        role=UserRole.USER,
    )
