from dataclasses import dataclass

import pytest

from src.models.account.account_models_create import AccountResponse
from src.models.credit.credit_models import CreditResponse
from src.models.credit.credit_models_repay import CreditRepayResponse
from src.steps.api_manager import ApiManager
from src.test_data.credit_data import (
    CREDIT_AMOUNT,
    CREDIT_TERM_MONTHS,
    FULL_REPAYMENT_AMOUNT,
)


@dataclass(frozen=True, slots=True)
class IssuedCredit:
    account: AccountResponse
    credit: CreditResponse


@dataclass(frozen=True, slots=True)
class RepaidCredit:
    account: AccountResponse
    credit: CreditResponse
    repayment: CreditRepayResponse


@pytest.fixture
def created_credit_account(
    credit_api_manager: ApiManager,
) -> AccountResponse:
    return credit_api_manager.account_steps.create_account()


@pytest.fixture
def issued_credit(
    credit_api_manager: ApiManager,
    created_credit_account: AccountResponse,
) -> IssuedCredit:
    credit = credit_api_manager.credit_steps.create_credit(
        account_id=created_credit_account.id,
        amount=CREDIT_AMOUNT,
        term_months=CREDIT_TERM_MONTHS,
    )

    return IssuedCredit(
        account=created_credit_account,
        credit=credit,
    )


@pytest.fixture
def repaid_credit(
    credit_api_manager: ApiManager,
    issued_credit: IssuedCredit,
) -> RepaidCredit:
    repayment = credit_api_manager.credit_steps.repay_credit(
        credit_id=issued_credit.credit.credit_id,
        account_id=issued_credit.account.id,
        amount=FULL_REPAYMENT_AMOUNT,
    )

    return RepaidCredit(
        account=issued_credit.account,
        credit=issued_credit.credit,
        repayment=repayment,
    )
