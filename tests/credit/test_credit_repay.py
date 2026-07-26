class TestRepayCredit:
    def test_repay_credit(self, credit_steps, created_credit_account):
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
