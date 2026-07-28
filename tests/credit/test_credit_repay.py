import allure
import pytest


pytestmark = [
    pytest.mark.regression,
    pytest.mark.credit,
]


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
