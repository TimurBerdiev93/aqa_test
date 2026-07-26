class TestCreditRequest:
    def test_credit_request_valid(self, credit_steps, created_credit_account):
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





