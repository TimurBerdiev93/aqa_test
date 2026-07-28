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


class TestRepayCredit:
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.db
    def test_repay_credit(
            self,
            credit_steps,
            created_credit_account,
            credit_repository,
            account_repository,
            transaction_repository
    ) -> None:
        account_id = created_credit_account.id
        credit_amount = 10000.00
        repay_amount = 10000.00
        term_months = 12
        data = credit_steps.create_credit(
            account_id=account_id,
            amount=credit_amount,
            term_months=term_months
        )

        repay_data = credit_steps.credit_repay(
            credit_id=data.credit_id,
            account_id=data.account_id,
            amount=repay_amount
        )

        assert repay_data.credit_id == data.credit_id
        assert repay_data.amount_deposit == repay_amount

        with allure.step(
                f"Проверить кредит по id={data.credit_id} в базе данных"
        ):
            db_credit = credit_repository.get_by_id(data.credit_id)

            assert db_credit is not None
            assert db_credit.id == data.credit_id
            assert db_credit.account_id == account_id
            assert db_credit.amount == repay_amount
            assert db_credit.term_months == term_months
            assert db_credit.balance == credit_amount - repay_amount

        with allure.step(
                f"Проверить баланс счета по id={data.account_id} в базе данных"
        ):
            db_account = account_repository.get_by_id(data.account_id)

            assert db_account is not None
            assert db_account.balance == (
                created_credit_account.balance + credit_amount - repay_amount
            )

        with allure.step("Проверить транзакцию в базе данных"):
            db_transaction = transaction_repository.get_repay(
                account_id=account_id,
                credit_id=data.credit_id,
                amount=repay_amount,
            )

            assert db_transaction is not None
            assert db_transaction.credit_id == data.credit_id
            assert db_transaction.from_account_id == account_id
            assert db_transaction.to_account_id is None
            assert db_transaction.amount == repay_amount
            assert db_transaction.transaction_type == "credit_repayment"
            assert db_transaction.created_at is not None

    @pytest.mark.negative
    def test_repay_credit_invalid(self, credit_steps, created_credit_account):
        account_id = created_credit_account.id
        credit_amount = 10000.00
        repay_amount = 5000.00
        term_months = 12
        created_credit = credit_steps.create_credit(
            account_id=account_id,
            amount=credit_amount,
            term_months=term_months
        )

        repay_error = credit_steps.credit_repay_invalid(
            credit_id=created_credit.credit_id,
            account_id=created_credit.account_id,
            amount=repay_amount
        )

        assert repay_error.error == "The amount is not enough. Credit balance: -10000"


class TestAllHistory:
    @pytest.mark.positive
    def test_all_history(self, credit_steps, created_credit_account, created_credit_user):
        user_id = created_credit_user.id
        account_id = created_credit_account.id
        credit_amount = 10000.00
        repay_amount = credit_amount
        term_months = 12
        created_credit = credit_steps.create_credit(
            account_id=account_id,
            amount=credit_amount,
            term_months=term_months
        )

        credit_steps.credit_repay(
            credit_id=created_credit.credit_id,
            account_id=account_id,
            amount=repay_amount
        )

        history_credit_response = credit_steps.credit_all_history()

        found_credit = next(
            credit
            for credit in history_credit_response.credits
            if credit.credit_id == created_credit.credit_id
        )

        assert history_credit_response.user_id == user_id
        assert found_credit.credit_id == created_credit.credit_id
        assert found_credit.balance == 0.0
        assert found_credit.account_id == account_id
        assert found_credit.amount == credit_amount
        assert found_credit.term_months == term_months
        assert found_credit.created_at

    @pytest.mark.negative
    def test_all_history_invalid(self, user_credit_steps):
        error_response = user_credit_steps.credit_history_invalid()

        assert error_response.detail == "Forbidden: ROLE_CREDIT access required"
