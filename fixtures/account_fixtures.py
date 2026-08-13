from dataclasses import dataclass

import pytest

from src.models.account.account_models_create import AccountResponse
from src.steps.api_manager import ApiManager
from src.test_data.account_data import (
    DEPOSIT_AMOUNT,
    INSUFFICIENT_FUNDS_BALANCE,
    TRANSFER_AMOUNT,
    TRANSFER_FUNDING_AMOUNT,
)


@dataclass(frozen=True, slots=True)
class FundedAccount:
    account: AccountResponse
    funding_amount: float


@dataclass(frozen=True, slots=True)
class FundedAccountPair:
    sender: AccountResponse
    receiver: AccountResponse
    funding_amount: float


@dataclass(frozen=True, slots=True)
class PreparedTransfer:
    sender: AccountResponse
    receiver: AccountResponse
    funding_amount: float
    transfer_amount: float


@pytest.fixture
def created_account(
    api_manager: ApiManager,
) -> AccountResponse:
    return api_manager.account_steps.create_account()


@pytest.fixture
def funded_account(
    api_manager: ApiManager,
    created_account: AccountResponse,
) -> FundedAccount:
    api_manager.account_steps.deposit(
        account_id=created_account.id,
        amount=DEPOSIT_AMOUNT,
    )

    return FundedAccount(
        account=created_account,
        funding_amount=DEPOSIT_AMOUNT,
    )


@pytest.fixture
def funded_account_pair(
    api_manager: ApiManager,
) -> FundedAccountPair:
    sender = api_manager.account_steps.create_account()
    receiver = api_manager.account_steps.create_account()

    api_manager.account_steps.deposit(
        account_id=sender.id,
        amount=TRANSFER_FUNDING_AMOUNT,
    )

    return FundedAccountPair(
        sender=sender,
        receiver=receiver,
        funding_amount=TRANSFER_FUNDING_AMOUNT,
    )


@pytest.fixture
def insufficiently_funded_account_pair(
    api_manager: ApiManager,
) -> FundedAccountPair:
    sender = api_manager.account_steps.create_account()
    receiver = api_manager.account_steps.create_account()

    api_manager.account_steps.deposit(
        account_id=sender.id,
        amount=INSUFFICIENT_FUNDS_BALANCE,
    )

    return FundedAccountPair(
        sender=sender,
        receiver=receiver,
        funding_amount=INSUFFICIENT_FUNDS_BALANCE,
    )


@pytest.fixture
def prepared_transfer(
    api_manager: ApiManager,
    funded_account_pair: FundedAccountPair,
) -> PreparedTransfer:
    api_manager.account_steps.transfer(
        from_account_id=funded_account_pair.sender.id,
        to_account_id=funded_account_pair.receiver.id,
        amount=TRANSFER_AMOUNT,
    )

    return PreparedTransfer(
        sender=funded_account_pair.sender,
        receiver=funded_account_pair.receiver,
        funding_amount=funded_account_pair.funding_amount,
        transfer_amount=TRANSFER_AMOUNT,
    )
