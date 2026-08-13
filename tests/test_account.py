import allure
import pytest

from fixtures.account_fixtures import (
    FundedAccount,
    FundedAccountPair,
    PreparedTransfer,
)
from src.db.steps.account_db_steps import AccountDbSteps
from src.models.account.account_models_create import AccountResponse
from src.models.admin.admin_models import AdminResponse
from src.steps.api_manager import ApiManager
from src.test_data.account_data import (
    DEPOSIT_AMOUNT,
    INSUFFICIENT_TRANSFER_AMOUNT,
    INVALID_DEPOSIT_AMOUNT,
    INVALID_TOKEN_ERROR_CODE,
    TRANSFER_AMOUNT,
    UNKNOWN_ACCOUNT_ID,
)
from src.test_data.error_messages import (
    ErrorMessage,
    account_not_found_message,
    insufficient_funds_message,
)


pytestmark = [
    pytest.mark.regression,
    pytest.mark.account,
]


class TestCreateAccount:
    @allure.title("Успешное создание банковского счёта")
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.db
    def test_account_create_valid(
        self,
        api_manager: ApiManager,
        account_db_steps: AccountDbSteps,
    ) -> None:
        account = api_manager.account_steps.create_account()

        assert account.id > 0
        assert account.balance == 0
        assert account.number.isdigit()

        account_db_steps.assert_account_created(account=account)

    @pytest.mark.negative
    def test_create_account_with_invalid_token(
        self,
        invalid_token_api_manager: ApiManager,
    ) -> None:
        error_response = (
            invalid_token_api_manager
            .account_steps
            .create_account_with_invalid_token()
        )

        assert error_response.code == INVALID_TOKEN_ERROR_CODE
        assert error_response.message == ErrorMessage.INVALID_JWT_TOKEN


class TestAccountDeposit:
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.db
    def test_deposit_valid(
        self,
        api_manager: ApiManager,
        created_account: AccountResponse,
        account_db_steps: AccountDbSteps,
    ) -> None:
        deposit = api_manager.account_steps.deposit(
            account_id=created_account.id,
            amount=DEPOSIT_AMOUNT,
        )

        assert deposit.account_id == created_account.id
        assert deposit.balance == created_account.balance + DEPOSIT_AMOUNT

        account_db_steps.assert_deposit_persisted(
            account=created_account,
            amount=DEPOSIT_AMOUNT,
        )

    @pytest.mark.negative
    def test_deposit_with_invalid_amount(
        self,
        api_manager: ApiManager,
        created_account: AccountResponse,
    ) -> None:
        error_response = (
            api_manager.account_steps.deposit_with_invalid_amount(
                account_id=created_account.id,
                amount=INVALID_DEPOSIT_AMOUNT,
            )
        )

        assert error_response.error == ErrorMessage.INVALID_DEPOSIT_AMOUNT


class TestAccountTransfer:
    @allure.title("Успешный перевод между банковскими счетами")
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.db
    def test_account_transfer_valid(
        self,
        api_manager: ApiManager,
        funded_account_pair: FundedAccountPair,
        account_db_steps: AccountDbSteps,
    ) -> None:
        transfer = api_manager.account_steps.transfer(
            from_account_id=funded_account_pair.sender.id,
            to_account_id=funded_account_pair.receiver.id,
            amount=TRANSFER_AMOUNT,
        )

        assert transfer.from_account_id == funded_account_pair.sender.id
        assert transfer.to_account_id == funded_account_pair.receiver.id
        assert (
            transfer.from_account_id_balance
            == funded_account_pair.funding_amount - TRANSFER_AMOUNT
        )

        account_db_steps.assert_transfer_persisted(
            sender=funded_account_pair.sender,
            receiver=funded_account_pair.receiver,
            funding_amount=funded_account_pair.funding_amount,
            transfer_amount=TRANSFER_AMOUNT,
        )

    @pytest.mark.negative
    def test_transfer_with_insufficient_funds(
        self,
        api_manager: ApiManager,
        insufficiently_funded_account_pair: FundedAccountPair,
    ) -> None:
        error_response = (
            api_manager.account_steps.transfer_with_insufficient_funds(
                from_account_id=(
                    insufficiently_funded_account_pair.sender.id
                ),
                to_account_id=(
                    insufficiently_funded_account_pair.receiver.id
                ),
                amount=INSUFFICIENT_TRANSFER_AMOUNT,
            )
        )

        assert error_response.error == insufficient_funds_message(
            current_balance=(
                insufficiently_funded_account_pair.funding_amount
            ),
            required_amount=INSUFFICIENT_TRANSFER_AMOUNT,
        )


class TestAccountTransaction:
    @pytest.mark.positive
    def test_account_transaction_deposit_history_valid(
        self,
        api_manager: ApiManager,
        funded_account: FundedAccount,
    ) -> None:
        history = api_manager.account_steps.get_transaction_history(
            account_id=funded_account.account.id,
        )
        deposit_transaction = (
            api_manager.account_steps.find_transaction_by_type(
                history=history,
                transaction_type="deposit",
            )
        )

        assert history.id == funded_account.account.id
        assert (
            history.balance
            == funded_account.account.balance
            + funded_account.funding_amount
        )
        assert deposit_transaction.amount == funded_account.funding_amount
        assert deposit_transaction.to_account_id == funded_account.account.id

    @pytest.mark.positive
    def test_account_transaction_transfer_history_valid(
        self,
        api_manager: ApiManager,
        prepared_transfer: PreparedTransfer,
    ) -> None:
        history = api_manager.account_steps.get_transaction_history(
            account_id=prepared_transfer.sender.id,
        )
        transfer_transaction = (
            api_manager.account_steps.find_transaction_by_type(
                history=history,
                transaction_type="transfer_out",
            )
        )

        assert history.id == prepared_transfer.sender.id
        assert (
            history.balance
            == prepared_transfer.funding_amount
            - prepared_transfer.transfer_amount
        )
        assert transfer_transaction.amount == -prepared_transfer.transfer_amount
        assert transfer_transaction.from_account_id == prepared_transfer.sender.id
        assert transfer_transaction.to_account_id == prepared_transfer.receiver.id

    @pytest.mark.negative
    def test_get_history_for_unknown_account(
        self,
        api_manager: ApiManager,
        created_user: AdminResponse,
    ) -> None:
        error_response = (
            api_manager.account_steps.get_history_for_unknown_account(
                account_id=UNKNOWN_ACCOUNT_ID,
            )
        )

        assert error_response.error == account_not_found_message(
            account_id=UNKNOWN_ACCOUNT_ID,
            user_id=created_user.id,
        )
