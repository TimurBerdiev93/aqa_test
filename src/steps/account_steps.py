import allure

from src.models.account.account_models_transfer import AccountTransferRequest, AccountTransferResponse
from src.services.account_service import AccountService
from http import HTTPStatus
from src.models.account.account_models_create import AccountResponse
from src.models.account.account_models_deposit import AccountDepositRequest, AccountDepositResponse
from src.models.account.account_models_transaction_id import AccountTransactionIdResponse
from src.models.error.error_models import UnauthorizedErrorResponse, ErrorResponse


class AccountSteps:
    def __init__(self, account_service: AccountService) -> None:
        self.account_service = account_service

    @allure.step("Создать банковский счет")
    def create_account(self) -> AccountResponse:
        response = self.account_service.create_account()

        assert response.status_code == HTTPStatus.CREATED

        return AccountResponse.model_validate(response.json())

    @allure.step("Пополнить счет")
    def account_deposit(self, account_id: int, amount: float) -> AccountDepositResponse:
        payload = AccountDepositRequest(
            account_id=account_id,
            amount=amount
        )

        deposit_response = self.account_service.account_deposit(payload)

        assert deposit_response.status_code == HTTPStatus.OK

        data = AccountDepositResponse.model_validate(deposit_response.json())

        assert data.account_id == payload.account_id
        assert data.balance == payload.amount

        return data

    @allure.step("Перевести деньги между счетами")
    def account_transfer(
            self,
            from_account_id: int,
            to_account_id: int,
            amount: float
    ) -> AccountTransferResponse:
        payload = AccountTransferRequest(
            from_account_id=from_account_id,
            to_account_id=to_account_id,
            amount=amount
        )

        transfer_response = self.account_service.account_transfer(payload)

        assert transfer_response.status_code == HTTPStatus.OK

        return AccountTransferResponse.model_validate(transfer_response.json())

    def get_transaction_history(self, account_id: int) -> AccountTransactionIdResponse:
        response = self.account_service.get_transactions_to_id(account_id)

        assert response.status_code == HTTPStatus.OK

        return AccountTransactionIdResponse.model_validate(response.json())

    def created_invalid_account(self) -> UnauthorizedErrorResponse:
        response = self.account_service.create_account()

        assert response.status_code == HTTPStatus.UNAUTHORIZED, response.text

        return UnauthorizedErrorResponse.model_validate(response.json())

    def deposit_account_invalid(self, account_id: int, amount: float) -> ErrorResponse:
        payload = AccountDepositRequest(
            account_id=account_id,
            amount=amount
        )
        response = self.account_service.account_deposit(payload)

        assert response.status_code == HTTPStatus.BAD_REQUEST, response.text

        return ErrorResponse.model_validate(response.json())

    def invalid_transfer_account(self, from_account_id: int, to_account_id: int, amount: float) -> ErrorResponse:
        payload = AccountTransferRequest(
            from_account_id=from_account_id,
            to_account_id=to_account_id,
            amount=amount
        )

        response = self.account_service.account_transfer(payload)

        assert response.status_code == HTTPStatus.UNPROCESSABLE_ENTITY

        return ErrorResponse.model_validate(response.json())

    def invalid_history_account_transaction(self, account_id: int) -> ErrorResponse:
        response = self.account_service.get_transactions_to_id(account_id)

        assert response.status_code == HTTPStatus.NOT_FOUND, response.text

        return ErrorResponse.model_validate(response.json())







