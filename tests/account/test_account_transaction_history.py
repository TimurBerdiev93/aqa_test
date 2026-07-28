import pytest


pytestmark = [
    pytest.mark.regression,
    pytest.mark.account,
]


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
