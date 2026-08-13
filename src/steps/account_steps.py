from http import HTTPStatus

import allure

from src.models.account.account_models_create import AccountResponse
from src.models.account.account_models_deposit import (
    AccountDepositRequest,
    AccountDepositResponse,
)
from src.models.account.account_models_transaction_id import (
    AccountTransactionIdResponse,
    Transaction,
)
from src.models.account.account_models_transfer import (
    AccountTransferRequest,
    AccountTransferResponse,
)
from src.models.error.error_models import (
    ErrorResponse,
    UnauthorizedErrorResponse,
)
from src.services.account_service import AccountService
from src.validators.response_validator import validate_response


class AccountSteps:
    def __init__(
        self,
        account_service: AccountService,
    ) -> None:
        self.account_service = account_service

    @allure.step("Создать банковский счёт")
    def create_account(self) -> AccountResponse:
        response = self.account_service.create_account()

        return validate_response(
            response=response,
            expected_status=HTTPStatus.CREATED,
            response_model=AccountResponse,
        )

    @allure.step("Пополнить счёт с id={account_id} на {amount}")
    def deposit(
        self,
        account_id: int,
        amount: float,
    ) -> AccountDepositResponse:
        payload = AccountDepositRequest(
            account_id=account_id,
            amount=amount,
        )
        response = self.account_service.account_deposit(payload=payload)

        return validate_response(
            response=response,
            expected_status=HTTPStatus.OK,
            response_model=AccountDepositResponse,
        )

    @allure.step(
        "Перевести {amount} со счёта {from_account_id} "
        "на счёт {to_account_id}"
    )
    def transfer(
        self,
        from_account_id: int,
        to_account_id: int,
        amount: float,
    ) -> AccountTransferResponse:
        payload = AccountTransferRequest(
            from_account_id=from_account_id,
            to_account_id=to_account_id,
            amount=amount,
        )
        response = self.account_service.account_transfer(payload=payload)

        return validate_response(
            response=response,
            expected_status=HTTPStatus.OK,
            response_model=AccountTransferResponse,
        )

    @allure.step("Получить историю транзакций счёта с id={account_id}")
    def get_transaction_history(
        self,
        account_id: int,
    ) -> AccountTransactionIdResponse:
        response = self.account_service.get_transactions_to_id(
            account_id=account_id,
        )

        return validate_response(
            response=response,
            expected_status=HTTPStatus.OK,
            response_model=AccountTransactionIdResponse,
        )

    @allure.step("Создать счёт с невалидным JWT")
    def create_account_with_invalid_token(
        self,
    ) -> UnauthorizedErrorResponse:
        response = self.account_service.create_account()

        return validate_response(
            response=response,
            expected_status=HTTPStatus.UNAUTHORIZED,
            response_model=UnauthorizedErrorResponse,
        )

    @allure.step("Пополнить счёт на невалидную сумму {amount}")
    def deposit_with_invalid_amount(
        self,
        account_id: int,
        amount: float,
    ) -> ErrorResponse:
        payload = AccountDepositRequest(
            account_id=account_id,
            amount=amount,
        )
        response = self.account_service.account_deposit(payload=payload)

        return validate_response(
            response=response,
            expected_status=HTTPStatus.BAD_REQUEST,
            response_model=ErrorResponse,
        )

    @allure.step("Перевести сумму, превышающую баланс счёта")
    def transfer_with_insufficient_funds(
        self,
        from_account_id: int,
        to_account_id: int,
        amount: float,
    ) -> ErrorResponse:
        payload = AccountTransferRequest(
            from_account_id=from_account_id,
            to_account_id=to_account_id,
            amount=amount,
        )
        response = self.account_service.account_transfer(payload=payload)

        return validate_response(
            response=response,
            expected_status=HTTPStatus.UNPROCESSABLE_ENTITY,
            response_model=ErrorResponse,
        )

    @allure.step("Получить историю неизвестного счёта с id={account_id}")
    def get_history_for_unknown_account(
        self,
        account_id: int,
    ) -> ErrorResponse:
        response = self.account_service.get_transactions_to_id(
            account_id=account_id,
        )

        return validate_response(
            response=response,
            expected_status=HTTPStatus.NOT_FOUND,
            response_model=ErrorResponse,
        )

    @allure.step("Найти транзакцию типа {transaction_type}")
    def find_transaction_by_type(
        self,
        history: AccountTransactionIdResponse,
        transaction_type: str,
    ) -> Transaction:
        transaction = next(
            (
                item
                for item in history.transactions
                if item.type == transaction_type
            ),
            None,
        )

        assert transaction is not None, (
            f"Transaction with type {transaction_type!r} was not found"
        )

        return transaction
