from http import HTTPStatus

import allure

from src.models.auth_models import LoginRequest, LoginResponse
from src.models.error.error_models import ErrorResponse
from src.services.auth_service import AuthService
from src.validators.response_validator import validate_response


class AuthSteps:
    def __init__(
        self,
        auth_service: AuthService,
    ) -> None:
        self.auth_service = auth_service

    def login(
        self,
        request: LoginRequest,
    ) -> LoginResponse:
        with allure.step("Авторизоваться с валидными учётными данными"):
            response = self.auth_service.login(login_data=request)

            return validate_response(
                response=response,
                expected_status=HTTPStatus.OK,
                response_model=LoginResponse,
            )

    def login_with_invalid_credentials(
        self,
        payload: dict[str, object],
    ) -> ErrorResponse:
        with allure.step(
            "Авторизоваться с невалидными учётными данными"
        ):
            response = self.auth_service.login(login_data=payload)

            return validate_response(
                response=response,
                expected_status=HTTPStatus.UNAUTHORIZED,
                response_model=ErrorResponse,
            )

    def login_with_invalid_payload(
        self,
        payload: dict[str, object],
    ) -> ErrorResponse:
        with allure.step(
            "Отправить невалидное тело запроса авторизации"
        ):
            response = self.auth_service.login(login_data=payload)

            return validate_response(
                response=response,
                expected_status=HTTPStatus.BAD_REQUEST,
                response_model=ErrorResponse,
            )
