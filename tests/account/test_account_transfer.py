import allure
import pytest


pytestmark = [
    pytest.mark.regression,
    pytest.mark.account,
]


class TestAccountTransfer:
    @allure.title("Успешный перевод между банковскими счетами")
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.db
    def test_account_transfer_valid(self, account_steps, account_repository, transaction_repository) -> None:
        first_account = account_steps.create_account()
        second_account = account_steps.create_account()
        deposit_amount = 9000.00
        transfer_amount = 500.00

        account_steps.account_deposit(
            account_id=first_account.id,
            amount=deposit_amount
        )

        transfer = account_steps.account_transfer(
            from_account_id=first_account.id,
            to_account_id=second_account.id,
            amount=transfer_amount
        )

        assert transfer.from_account_id == first_account.id
        assert transfer.to_account_id == second_account.id

        expected_balance = deposit_amount - transfer_amount
        assert transfer.from_account_id_balance == expected_balance

        with allure.step("Проверить балансы счетов в базе данных"):
            db_sender = account_repository.get_by_id(first_account.id)
            db_receiver = account_repository.get_by_id(second_account.id)

            assert db_sender is not None
            assert db_receiver is not None

            assert db_sender.balance == first_account.balance + deposit_amount - transfer_amount
            assert db_receiver.balance == second_account.balance + transfer_amount

        with allure.step("Проверить транзакцию перевода в базе данных"):
            db_transaction = transaction_repository.get_transfer(
                from_account_id=first_account.id,
                to_account_id=second_account.id,
                amount=transfer_amount
            )

            assert db_transaction is not None
            assert db_transaction.from_account_id == first_account.id
            assert db_transaction.to_account_id == second_account.id
            assert db_transaction.amount == transfer_amount
            assert db_transaction.credit_id is None
            assert db_transaction.transaction_type == "transfer"
            assert db_transaction.created_at is not None

    @pytest.mark.negative
    def test_invalid_account_transfer(self, account_steps):
        first_account = account_steps.create_account()
        second_account = account_steps.create_account()
        deposit_amount = 1000.00
        transfer_amount = 1499.00

        account_steps.account_deposit(
            account_id=first_account.id,
            amount=deposit_amount
        )

        transfer_error = account_steps.invalid_transfer_account(
            from_account_id=first_account.id,
            to_account_id=second_account.id,
            amount=transfer_amount
        )

        assert transfer_error.error == (
            f"Insufficient funds. Current balance: {deposit_amount:.2f}, required: {transfer_amount:.2f}"
        )
