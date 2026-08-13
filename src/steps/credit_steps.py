from http import HTTPStatus

import allure

from src.models.credit.credit_models import CreditRequest, CreditResponse
from src.models.credit.credit_models_history import (
    Credit,
    CreditHistoryResponse,
)
from src.models.credit.credit_models_repay import (
    CreditRepayRequest,
    CreditRepayResponse,
)
from src.models.error.error_models import (
    ErrorResponse,
    ProblemDetailsResponse,
)
from src.services.credit_service import CreditService
from src.validators.response_validator import validate_response


class CreditSteps:
    def __init__(
        self,
        credit_service: CreditService,
    ) -> None:
        self.credit_service = credit_service

    @allure.step("Оформить кредит на сумму {amount}")
    def create_credit(
        self,
        account_id: int,
        amount: float,
        term_months: int,
    ) -> CreditResponse:
        payload = CreditRequest(
            account_id=account_id,
            amount=amount,
            term_months=term_months,
        )
        response = self.credit_service.create_credit(
            credit_data=payload,
        )

        return validate_response(
            response=response,
            expected_status=HTTPStatus.CREATED,
            response_model=CreditResponse,
        )

    @allure.step("Погасить кредит с id={credit_id} на сумму {amount}")
    def repay_credit(
        self,
        credit_id: int,
        account_id: int,
        amount: float,
    ) -> CreditRepayResponse:
        payload = CreditRepayRequest(
            credit_id=credit_id,
            account_id=account_id,
            amount=amount,
        )
        response = self.credit_service.credit_repay(
            credit_data=payload,
        )

        return validate_response(
            response=response,
            expected_status=HTTPStatus.OK,
            response_model=CreditRepayResponse,
        )

    @allure.step("Получить историю кредитов")
    def get_credit_history(self) -> CreditHistoryResponse:
        response = self.credit_service.credit_all_history()

        return validate_response(
            response=response,
            expected_status=HTTPStatus.OK,
            response_model=CreditHistoryResponse,
        )

    @allure.step("Оформить кредит для неизвестного счёта")
    def create_credit_for_unknown_account(
        self,
        account_id: int,
        amount: float,
        term_months: int,
    ) -> ErrorResponse:
        payload = CreditRequest(
            account_id=account_id,
            amount=amount,
            term_months=term_months,
        )
        response = self.credit_service.create_credit(
            credit_data=payload,
        )

        return validate_response(
            response=response,
            expected_status=HTTPStatus.NOT_FOUND,
            response_model=ErrorResponse,
        )

    @allure.step("Погасить кредит на недостаточную сумму")
    def repay_credit_with_insufficient_amount(
        self,
        credit_id: int,
        account_id: int,
        amount: float,
    ) -> ErrorResponse:
        payload = CreditRepayRequest(
            credit_id=credit_id,
            account_id=account_id,
            amount=amount,
        )
        response = self.credit_service.credit_repay(
            credit_data=payload,
        )

        return validate_response(
            response=response,
            expected_status=HTTPStatus.UNPROCESSABLE_ENTITY,
            response_model=ErrorResponse,
        )

    @allure.step("Получить историю кредитов без кредитной роли")
    def get_history_without_credit_role(
        self,
    ) -> ProblemDetailsResponse:
        response = self.credit_service.credit_all_history()

        return validate_response(
            response=response,
            expected_status=HTTPStatus.FORBIDDEN,
            response_model=ProblemDetailsResponse,
        )

    @allure.step("Найти кредит с id={credit_id} в истории")
    def find_credit_by_id(
        self,
        history: CreditHistoryResponse,
        credit_id: int,
    ) -> Credit:
        credit = next(
            (
                item
                for item in history.credits
                if item.credit_id == credit_id
            ),
            None,
        )

        assert credit is not None, (
            f"Credit with id={credit_id} was not found in history"
        )

        return credit
