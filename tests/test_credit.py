import pytest

from fixtures.credit_fixtures import IssuedCredit, RepaidCredit
from src.db.steps.credit_db_steps import CreditDbSteps
from src.models.account.account_models_create import AccountResponse
from src.models.admin.admin_models import AdminResponse
from src.steps.api_manager import ApiManager
from src.test_data.account_data import UNKNOWN_ACCOUNT_ID
from src.test_data.credit_data import (
    CREDIT_ISSUE_AMOUNT,
    CREDIT_TERM_MONTHS,
    FULL_REPAYMENT_AMOUNT,
    INSUFFICIENT_REPAYMENT_AMOUNT,
)
from src.test_data.error_messages import (
    ErrorMessage,
    account_not_found_message,
    insufficient_credit_repay_message,
)


pytestmark = [
    pytest.mark.regression,
    pytest.mark.credit,
]


class TestCreditRequest:
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.db
    def test_credit_request_valid(
        self,
        credit_api_manager: ApiManager,
        created_credit_account: AccountResponse,
        credit_db_steps: CreditDbSteps,
    ) -> None:
        credit = credit_api_manager.credit_steps.create_credit(
            account_id=created_credit_account.id,
            amount=CREDIT_ISSUE_AMOUNT,
            term_months=CREDIT_TERM_MONTHS,
        )

        assert credit.credit_id > 0
        assert credit.account_id == created_credit_account.id
        assert credit.balance == CREDIT_ISSUE_AMOUNT
        assert credit.term_months == CREDIT_TERM_MONTHS

        credit_db_steps.assert_credit_issued(
            account=created_credit_account,
            credit=credit,
        )

    @pytest.mark.negative
    def test_create_credit_for_unknown_account(
        self,
        credit_api_manager: ApiManager,
        created_credit_user: AdminResponse,
    ) -> None:
        error_response = (
            credit_api_manager
            .credit_steps
            .create_credit_for_unknown_account(
                account_id=UNKNOWN_ACCOUNT_ID,
                amount=CREDIT_ISSUE_AMOUNT,
                term_months=CREDIT_TERM_MONTHS,
            )
        )

        assert error_response.error == account_not_found_message(
            account_id=UNKNOWN_ACCOUNT_ID,
            user_id=created_credit_user.id,
        )


class TestRepayCredit:
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.db
    def test_repay_credit_valid(
        self,
        credit_api_manager: ApiManager,
        issued_credit: IssuedCredit,
        credit_db_steps: CreditDbSteps,
    ) -> None:
        repayment = credit_api_manager.credit_steps.repay_credit(
            credit_id=issued_credit.credit.credit_id,
            account_id=issued_credit.account.id,
            amount=FULL_REPAYMENT_AMOUNT,
        )

        assert repayment.credit_id == issued_credit.credit.credit_id
        assert repayment.amount_deposit == FULL_REPAYMENT_AMOUNT

        credit_db_steps.assert_credit_repaid(
            account=issued_credit.account,
            credit=issued_credit.credit,
            repayment=repayment,
        )

    @pytest.mark.negative
    def test_repay_credit_with_insufficient_amount(
        self,
        credit_api_manager: ApiManager,
        issued_credit: IssuedCredit,
    ) -> None:
        error_response = (
            credit_api_manager
            .credit_steps
            .repay_credit_with_insufficient_amount(
                credit_id=issued_credit.credit.credit_id,
                account_id=issued_credit.account.id,
                amount=INSUFFICIENT_REPAYMENT_AMOUNT,
            )
        )

        assert (
            error_response.error
            == insufficient_credit_repay_message(
                credit_balance=-issued_credit.credit.amount,
            )
        )


class TestAllHistory:
    @pytest.mark.positive
    def test_all_history(
        self,
        credit_api_manager: ApiManager,
        repaid_credit: RepaidCredit,
        created_credit_user: AdminResponse,
    ) -> None:
        history = credit_api_manager.credit_steps.get_credit_history()
        found_credit = credit_api_manager.credit_steps.find_credit_by_id(
            history=history,
            credit_id=repaid_credit.credit.credit_id,
        )

        assert history.user_id == created_credit_user.id
        assert found_credit.credit_id == repaid_credit.credit.credit_id
        assert found_credit.account_id == repaid_credit.account.id
        assert found_credit.balance == 0

    @pytest.mark.negative
    def test_all_history_without_credit_role(
        self,
        api_manager: ApiManager,
    ) -> None:
        error_response = (
            api_manager.credit_steps.get_history_without_credit_role()
        )

        assert error_response.detail == ErrorMessage.CREDIT_ROLE_REQUIRED
