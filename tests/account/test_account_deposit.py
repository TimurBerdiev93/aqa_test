class TestAccountDeposit:
    def test_deposit_valid(self, account_steps):
        account = account_steps.create_account()
        deposit_amount = 1000.00
        deposit = account_steps.account_deposit(
            account_id=account.id,
            amount=deposit_amount
        )

        assert deposit.account_id == account.id
        assert deposit.balance == account.balance + deposit_amount

    def test_invalid_account_deposit(self, account_steps):
        account = account_steps.create_account()
        account_id = account.id
        deposit_amount = 999

        deposit_error = account_steps.deposit_account_invalid(
            account_id=account_id,
            amount=deposit_amount
        )

        assert deposit_error.error == "Amount must be between 1000 and 9000"





