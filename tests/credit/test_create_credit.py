import pytest
import allure


pytestmark = [
    pytest.mark.regression,
    pytest.mark.credit,
]


class TestCreditRequest:
    @pytest.mark.smoke
    @pytest.mark.positive
    def test_credit_request_valid(
            self, credit_steps,
            created_credit_account,
            credit_repository,
            account_repository,
            transaction_repository
    ):
        account_id = created_credit_account.id
        amount = 5000.00
        term_months = 12
        data = credit_steps.create_credit(
            account_id=account_id,
            amount=amount,
            term_months=term_months
        )

        assert data.credit_id > 0
        assert data.balance == amount
        assert data.account_id == account_id
        assert data.term_months == term_months

        with allure.step(
                f"Проверить кредит с id={data.credit_id} в базе данных"
        ):
            db_credit = credit_repository.get_by_id(data.credit_id)

            assert db_credit is not None
            assert db_credit.id == data.credit_id
            assert db_credit.account_id == account_id
            assert db_credit.amount == amount
            assert db_credit.term_months == term_months
            assert db_credit.balance == -amount
            assert db_credit.created_at is not None

        with allure.step(
                f"Проверить баланс счёта с id={account_id} в базе данных"
        ):
            db_account = account_repository.get_by_id(account_id)

            assert db_account is not None
            assert db_account.balance == (
                    created_credit_account.balance + amount
            )

        with allure.step(
                "Проверить транзакцию выдачи кредита в базе данных"
        ):
            db_transaction = transaction_repository.get_credit_issuance(
                account_id=account_id,
                amount=amount
            )

            assert db_transaction is not None
            assert db_transaction is not None
            assert db_transaction.from_account_id is None
            assert db_transaction.to_account_id == account_id
            assert db_transaction.credit_id is None
            assert db_transaction.amount == amount
            assert db_transaction.transaction_type == "credit_issuance"
            assert db_transaction.created_at is not None


    @pytest.mark.negative
    def test_create_credit_invalid(self, credit_steps, created_credit_user):
        user_id = created_credit_user.id
        account_id = 987
        amount = 5000
        term_month = 12
        error_response = credit_steps.created_credit_invalid(
            account_id=account_id,
            amount=amount,
            term_months=term_month
        )

        assert error_response.error == f"Account {account_id} not found or does not belong to userId {user_id}"




