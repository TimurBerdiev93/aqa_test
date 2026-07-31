import allure

from src.db.repositories.account_repository import AccountRepository
from src.db.repositories.transaction_repository import TransactionRepository
from src.models.account.account_models_create import AccountResponse


class AccountDbSteps:
    def __init__(
        self,
        account_repository: AccountRepository,
        transaction_repository: TransactionRepository,
    ) -> None:
        self.account_repository = account_repository
        self.transaction_repository = transaction_repository

    @allure.step("Проверить созданный счёт в базе данных")
    def assert_account_created(
        self,
        account: AccountResponse,
    ) -> None:
        db_account = self.account_repository.get_by_id(account.id)

        assert db_account is not None
        assert db_account.id == account.id
        assert db_account.number == account.number
        assert db_account.balance == account.balance

    @allure.step("Проверить пополнение счёта в базе данных")
    def assert_deposit_persisted(
        self,
        account: AccountResponse,
        amount: float,
    ) -> None:
        expected_balance = account.balance + amount
        db_account = self.account_repository.get_by_id(account.id)
        db_transaction = self.transaction_repository.get_deposit(
            account_id=account.id,
            amount=amount,
        )

        assert db_account is not None
        assert db_account.id == account.id
        assert db_account.balance == expected_balance

        assert db_transaction is not None
        assert db_transaction.to_account_id == account.id
        assert db_transaction.from_account_id is None
        assert db_transaction.credit_id is None
        assert db_transaction.amount == amount
        assert db_transaction.transaction_type == "deposit"
        assert db_transaction.created_at is not None

    @allure.step("Проверить перевод между счетами в базе данных")
    def assert_transfer_persisted(
        self,
        sender: AccountResponse,
        receiver: AccountResponse,
        funding_amount: float,
        transfer_amount: float,
    ) -> None:
        expected_sender_balance = (
            sender.balance + funding_amount - transfer_amount
        )
        expected_receiver_balance = receiver.balance + transfer_amount

        db_sender = self.account_repository.get_by_id(sender.id)
        db_receiver = self.account_repository.get_by_id(receiver.id)
        db_transaction = self.transaction_repository.get_transfer(
            from_account_id=sender.id,
            to_account_id=receiver.id,
            amount=transfer_amount,
        )

        assert db_sender is not None
        assert db_receiver is not None
        assert db_sender.balance == expected_sender_balance
        assert db_receiver.balance == expected_receiver_balance

        assert db_transaction is not None
        assert db_transaction.from_account_id == sender.id
        assert db_transaction.to_account_id == receiver.id
        assert db_transaction.amount == transfer_amount
        assert db_transaction.credit_id is None
        assert db_transaction.transaction_type == "transfer"
        assert db_transaction.created_at is not None
