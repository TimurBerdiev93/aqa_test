from http import HTTPStatus

import allure

from src.models.admin.admin_models import AdminRequest, AdminResponse
from src.models.admin.admin_models_users import User, UserListResponse
from src.models.error.error_models import ErrorResponse
from src.services.admin_service import AdminService
from src.validators.response_validator import (
    validate_response,
    validate_status,
)


class AdminSteps:
    def __init__(
        self,
        admin_service: AdminService,
    ) -> None:
        self.admin_service = admin_service

    def create_user(
        self,
        request: AdminRequest,
    ) -> AdminResponse:
        with allure.step("Создать пользователя"):
            response = self.admin_service.create_user(admin_data=request)

            return validate_response(
                response=response,
                expected_status=HTTPStatus.OK,
                response_model=AdminResponse,
            )

    @allure.step("Получить список пользователей")
    def get_all_users(self) -> UserListResponse:
        response = self.admin_service.get_all_users()

        return validate_response(
            response=response,
            expected_status=HTTPStatus.OK,
            response_model=UserListResponse,
        )

    @allure.step("Удалить всех пользователей")
    def delete_all_users(self) -> None:
        response = self.admin_service.delete_all_users()

        validate_status(
            response=response,
            expected_status=HTTPStatus.OK,
        )

    @allure.step("Удалить пользователя по id={user_id}")
    def delete_user_by_id(
        self,
        user_id: int,
    ) -> None:
        response = self.admin_service.delete_user_by_id(user_id=user_id)

        validate_status(
            response=response,
            expected_status=HTTPStatus.OK,
        )

    @allure.step(
        "Удалить тестового пользователя с id={user_id}, "
        "если он существует"
    )
    def delete_user_if_exists(
        self,
        user_id: int,
    ) -> None:
        response = self.admin_service.delete_user_by_id(user_id=user_id)

        if response.status_code == HTTPStatus.NOT_FOUND:
            return

        validate_status(
            response=response,
            expected_status=HTTPStatus.OK,
        )

    def create_duplicate_user(
        self,
        request: AdminRequest,
    ) -> ErrorResponse:
        with allure.step("Повторно создать существующего пользователя"):
            response = self.admin_service.create_user(admin_data=request)

            return validate_response(
                response=response,
                expected_status=HTTPStatus.CONFLICT,
                response_model=ErrorResponse,
            )

    @allure.step("Получить пользователей без роли администратора")
    def get_all_users_without_admin_role(self) -> ErrorResponse:
        response = self.admin_service.get_all_users()

        return validate_response(
            response=response,
            expected_status=HTTPStatus.UNAUTHORIZED,
            response_model=ErrorResponse,
        )

    @allure.step("Удалить пользователей без роли администратора")
    def delete_all_users_without_admin_role(self) -> ErrorResponse:
        response = self.admin_service.delete_all_users()

        return validate_response(
            response=response,
            expected_status=HTTPStatus.UNAUTHORIZED,
            response_model=ErrorResponse,
        )

    @allure.step("Удалить неизвестного пользователя по id={user_id}")
    def delete_unknown_user(
        self,
        user_id: int,
    ) -> ErrorResponse:
        response = self.admin_service.delete_user_by_id(user_id=user_id)

        return validate_response(
            response=response,
            expected_status=HTTPStatus.NOT_FOUND,
            response_model=ErrorResponse,
        )

    @allure.step("Найти пользователя с id={user_id} в ответе")
    def find_user_by_id(
        self,
        users: UserListResponse,
        user_id: int,
    ) -> User | None:
        return next(
            (
                user
                for user in users.root
                if user.id == user_id
            ),
            None,
        )
