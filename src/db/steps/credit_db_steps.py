import allure

from src.db.repositories.account_repository import AccountRepository
from src.db.repositories.credit_repository import CreditRepository
from src.db.repositories.transaction_repository import TransactionRepository
from src.models.account.account_models_create import AccountResponse
from src.models.credit.credit_models import CreditResponse
from src.models.credit.credit_models_repay import CreditRepayResponse


class CreditDbSteps:
    def __init__(
        self,
        credit_repository: CreditRepository,
        account_repository: AccountRepository,
        transaction_repository: TransactionRepository,
    ) -> None:
        self.credit_repository = credit_repository
        self.account_repository = account_repository
        self.transaction_repository = transaction_repository

    @allure.step("Проверить выдачу кредита в базе данных")
    def assert_credit_issued(
        self,
        account: AccountResponse,
        credit: CreditResponse,
    ) -> None:
        db_credit = self.credit_repository.get_by_id(credit.credit_id)
        db_account = self.account_repository.get_by_id(account.id)
        db_transaction = self.transaction_repository.get_credit_issuance(
            account_id=account.id,
            amount=credit.amount,
        )

        assert db_credit is not None
        assert db_credit.id == credit.credit_id
        assert db_credit.account_id == account.id
        assert db_credit.amount == credit.amount
        assert db_credit.term_months == credit.term_months
        assert db_credit.balance == -credit.amount
        assert db_credit.created_at is not None

        assert db_account is not None
        assert db_account.balance == account.balance + credit.amount

        assert db_transaction is not None
        assert db_transaction.from_account_id is None
        assert db_transaction.to_account_id == account.id
        assert db_transaction.credit_id is None
        assert db_transaction.amount == credit.amount
        assert db_transaction.transaction_type == "credit_issuance"
        assert db_transaction.created_at is not None

    @allure.step("Проверить погашение кредита в базе данных")
    def assert_credit_repaid(
        self,
        account: AccountResponse,
        credit: CreditResponse,
        repayment: CreditRepayResponse,
    ) -> None:
        expected_credit_balance = (
            -credit.amount + repayment.amount_deposit
        )
        expected_account_balance = (
            account.balance
            + credit.amount
            - repayment.amount_deposit
        )

        db_credit = self.credit_repository.get_by_id(credit.credit_id)
        db_account = self.account_repository.get_by_id(account.id)
        db_transaction = self.transaction_repository.get_repay(
            account_id=account.id,
            credit_id=credit.credit_id,
            amount=repayment.amount_deposit,
        )

        assert db_credit is not None
        assert db_credit.id == credit.credit_id
        assert db_credit.account_id == account.id
        assert db_credit.amount == credit.amount
        assert db_credit.term_months == credit.term_months
        assert db_credit.balance == expected_credit_balance

        assert db_account is not None
        assert db_account.balance == expected_account_balance

        assert db_transaction is not None
        assert db_transaction.credit_id == credit.credit_id
        assert db_transaction.from_account_id == account.id
        assert db_transaction.to_account_id is None
        assert db_transaction.amount == repayment.amount_deposit
        assert db_transaction.transaction_type == "credit_repayment"
        assert db_transaction.created_at is not None
