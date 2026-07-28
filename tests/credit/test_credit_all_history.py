import pytest


pytestmark = [
    pytest.mark.regression,
    pytest.mark.credit,
]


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
