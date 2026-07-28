import allure
import pytest


pytestmark = [
    pytest.mark.regression,
    pytest.mark.account,
]


class TestAccountDeposit:
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.db
    def test_deposit_valid(self, account_steps, account_repository, transaction_repository):
        account = account_steps.create_account()
        deposit_amount = 1000.00
        deposit = account_steps.account_deposit(
            account_id=account.id,
            amount=deposit_amount
        )

        expected_balance = account.balance + deposit_amount

        assert deposit.account_id == account.id
        assert deposit.balance == expected_balance

        with allure.step(
                f"Проверить баланс счёта с id={account.id} в базе данных"
        ):
            db_account = account_repository.get_by_id(account.id)

            assert db_account is not None
            assert db_account.id == account.id
            assert db_account.balance == expected_balance

        with allure.step(
                "Проверить транзакцию пополнения в базе данных"
        ):
            db_transaction = transaction_repository.get_deposit(
                account_id=account.id,
                amount=deposit_amount,
            )

            assert db_transaction is not None
            assert db_transaction.to_account_id == account.id
            assert db_transaction.from_account_id is None
            assert db_transaction.credit_id is None
            assert db_transaction.amount == deposit_amount
            assert db_transaction.transaction_type == "deposit"
            assert db_transaction.created_at is not None

    @pytest.mark.negative
    def test_invalid_account_deposit(self, account_steps):
        account = account_steps.create_account()
        account_id = account.id
        deposit_amount = 999

        deposit_error = account_steps.deposit_account_invalid(
            account_id=account_id,
            amount=deposit_amount
        )

        assert deposit_error.error == "Amount must be between 1000 and 9000"



