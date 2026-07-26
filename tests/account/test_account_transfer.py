class TestAccountTransfer:
    def test_account_transfer_valid(self, account_steps):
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
