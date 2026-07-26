from src.models.error.error_models import ErrorResponse, ProblemDetailsResponse
from src.services.credit_service import CreditService
from src.models.credit.credit_models import CreditRequest, CreditResponse
from src.models.credit.credit_models_repay import CreditRepayRequest, CreditRepayResponse
from src.models.credit.credit_models_history import CreditHistoryResponse
from http import HTTPStatus


class CreditSteps:
    def __init__(self, credit_service: CreditService) -> None:
        self.credit_service = credit_service

    def create_credit(self, account_id: int, amount: float, term_months: int) -> CreditResponse:
        paylod = CreditRequest(
            account_id=account_id,
            amount=amount,
            term_months=term_months
        )

        response = self.credit_service.create_credit(paylod)
        assert response.status_code == HTTPStatus.CREATED, response.text

        return CreditResponse.model_validate(response.json())

    def credit_repay(self, credit_id: int, account_id: int, amount: float) -> CreditRepayResponse:
        payload = CreditRepayRequest(
            credit_id=credit_id,
            account_id=account_id,
            amount=amount
        )

        response = self.credit_service.credit_repay(payload)
        assert response.status_code == HTTPStatus.OK, response.text

        return CreditRepayResponse.model_validate(response.json())

    def credit_all_history(self) -> CreditHistoryResponse:
        response = self.credit_service.credit_all_history()

        assert response.status_code == HTTPStatus.OK

        return CreditHistoryResponse.model_validate(response.json())

    def created_credit_invalid(self, account_id: int, amount: float, term_months) -> ErrorResponse:
        payload = CreditRequest(
            account_id=account_id,
            amount=amount,
            term_months=term_months
        )

        response = self.credit_service.create_credit(payload)

        assert response.status_code == HTTPStatus.NOT_FOUND, response.text

        return ErrorResponse.model_validate(response.json())

    def credit_repay_invalid(self, credit_id: int, account_id: int, amount: float) -> ErrorResponse:
        payload = CreditRepayRequest(
            credit_id=credit_id,
            account_id=account_id,
            amount=amount
        )

        response = self.credit_service.credit_repay(payload)

        assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY, response.text

        return ErrorResponse.model_validate(response.json())

    def credit_history_invalid(self) -> ProblemDetailsResponse:
        response = self.credit_service.credit_all_history()

        assert response.status_code == HTTPStatus.FORBIDDEN, response.text

        return ProblemDetailsResponse.model_validate(response.json())
