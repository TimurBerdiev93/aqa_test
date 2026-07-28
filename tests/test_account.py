import allure
import pytest


pytestmark = [
    pytest.mark.regression,
    pytest.mark.account,
]


class TestCreateAccount:
    @allure.title("Успешное создание банковского счета")
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.db
    def test_account_create_valid(self, account_steps, account_repository):
        data = account_steps.create_account()

        assert data.id > 0
        assert data.balance == 0
        assert data.number.isdigit()

        with allure.step(
                f"Проверить созданный счёт с id={data.id} в базе данных"
        ):
            db_account = account_repository.get_by_id(data.id)

            assert db_account is not None
            assert db_account.id == data.id
            assert db_account.balance == 0
            assert db_account.number == data.number

# Invalid create account by token
    @pytest.mark.negative
    def test_account_invalid(self, invalid_account_steps):
        error = invalid_account_steps.created_invalid_account()

        assert error.code == 401
        assert error.message == "Invalid JWT Token"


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


class TestAccountTransaction:
    @pytest.mark.positive
    def test_account_transaction_deposit_history_valid(self, account_steps):
        deposit_amount = 1000.00

        first_account = account_steps.create_account()

        account_steps.account_deposit(
            account_id=first_account.id,
            amount=deposit_amount
        )

        transaction_history_deposit = account_steps.get_transaction_history(first_account.id)

        deposit_transaction = next(
            transaction
            for transaction in transaction_history_deposit.transactions
            if transaction.type == "deposit"
            and transaction.to_account_id == first_account.id
            and transaction.amount == deposit_amount
        )

        assert transaction_history_deposit.id == first_account.id
        assert transaction_history_deposit.balance == first_account.balance + deposit_amount
        assert transaction_history_deposit.number == first_account.number
        assert len(transaction_history_deposit.transactions) == 1
        assert deposit_transaction.type == "deposit"
        assert deposit_transaction.transaction_id > 0
        assert deposit_transaction.amount == deposit_amount
        assert deposit_transaction.to_account_id == first_account.id

    @pytest.mark.positive
    def test_account_transaction_transfer_history_valid(self, account_steps):
        deposit_amount = 1000.00
        transfer_amount = 500.00

        first_account = account_steps.create_account()
        second_account = account_steps.create_account()

        account_steps.account_deposit(
            account_id=first_account.id,
            amount=deposit_amount
        )

        account_steps.account_transfer(
            from_account_id=first_account.id,
            to_account_id=second_account.id,
            amount=transfer_amount
        )

        transaction_history_transfer = account_steps.get_transaction_history(first_account.id)

        deposit_transaction = next(
            transaction
            for transaction in transaction_history_transfer.transactions
            if transaction.type == "transfer_out"
            and transaction.from_account_id == first_account.id
            and transaction.to_account_id == second_account.id
            and transaction.amount == -transfer_amount
        )
        assert transaction_history_transfer.id == first_account.id
        assert transaction_history_transfer.balance == deposit_amount - transfer_amount
        assert transaction_history_transfer.number == first_account.number
        assert len(transaction_history_transfer.transactions) == 2
        assert deposit_transaction.type == "transfer_out"
        assert deposit_transaction.transaction_id > 0
        assert deposit_transaction.amount == -transfer_amount
        assert deposit_transaction.from_account_id == first_account.id
        assert deposit_transaction.to_account_id == second_account.id

    @pytest.mark.negative
    def test_invalid_account_transaction_by_id(self, account_steps, created_user):
        user_id = created_user.id
        account_id = 99999999

        error_response = account_steps.invalid_history_account_transaction(account_id)

        assert error_response.error == f"Account {account_id} not found or does not belong to userId {user_id}"
