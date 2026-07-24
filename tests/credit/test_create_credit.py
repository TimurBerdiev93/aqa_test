from src.models.credit.credit_models import CreditRequest, CreditResponse
from http import HTTPStatus


class TestCreditRequest:
    def test_credit_request_valid(self, credit_service, created_credit_account):
        payload = CreditRequest(
            account_id=created_credit_account.id,
            amount=10000,
            term_months=12

        )
        response = credit_service.create_credit(payload)

        assert response.status_code == HTTPStatus.CREATED

        data = CreditResponse.model_validate(response.json())

        assert data.account_id == created_credit_account.id
        assert data.amount == payload.amount
        assert data.credit_id > 0
        assert data.term_months == payload.term_months

