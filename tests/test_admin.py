import pytest

from src.db.steps.user_db_steps import UserDbSteps
from src.models.admin.admin_models import AdminRequest, AdminResponse
from src.models.user_role import UserRole
from src.steps.api_manager import ApiManager
from src.test_data.admin_data import UNKNOWN_USER_ID
from src.test_data.error_messages import ErrorMessage


pytestmark = [
    pytest.mark.regression,
    pytest.mark.admin,
]


class TestCreateUser:
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.db
    def test_create_user_valid(
        self,
        created_user: AdminResponse,
        user_request_data: AdminRequest,
        user_db_steps: UserDbSteps,
    ) -> None:
        assert created_user.username == user_request_data.username
        assert created_user.role == UserRole.USER
        assert created_user.password != user_request_data.password

        user_db_steps.assert_user_created(
            user=created_user,
            raw_password=user_request_data.password,
        )

    @pytest.mark.negative
    @pytest.mark.known_bug
    def test_create_user_duplicate(
        self,
        admin_api_manager: ApiManager,
        duplicate_user_request_data: AdminRequest,
    ) -> None:
        error_response = (
            admin_api_manager.admin_steps.create_duplicate_user(
                request=duplicate_user_request_data,
            )
        )

        assert (
            error_response.error
            == ErrorMessage.DUPLICATE_USER_KNOWN_BUG
        )


class TestAllUsers:
    @pytest.mark.smoke
    @pytest.mark.positive
    def test_get_all_users(
        self,
        admin_api_manager: ApiManager,
        created_user: AdminResponse,
        created_credit_user: AdminResponse,
    ) -> None:
        users_response = admin_api_manager.admin_steps.get_all_users()

        found_user = admin_api_manager.admin_steps.find_user_by_id(
            users=users_response,
            user_id=created_user.id,
        )
        found_credit_user = admin_api_manager.admin_steps.find_user_by_id(
            users=users_response,
            user_id=created_credit_user.id,
        )

        assert found_user is not None
        assert found_user.username == created_user.username
        assert found_user.role == UserRole.USER

        assert found_credit_user is not None
        assert found_credit_user.username == created_credit_user.username
        assert found_credit_user.role == UserRole.CREDIT_SECRET

    @pytest.mark.negative
    @pytest.mark.known_bug
    def test_get_all_users_without_admin_role(
        self,
        api_manager: ApiManager,
    ) -> None:
        error_response = (
            api_manager.admin_steps.get_all_users_without_admin_role()
        )

        assert error_response.error == ErrorMessage.ADMIN_ACCESS_REQUIRED


class TestDeleteAllUsers:
    @pytest.mark.positive
    @pytest.mark.destructive
    def test_delete_all_users(
        self,
        admin_api_manager: ApiManager,
        created_user: AdminResponse,
        created_credit_user: AdminResponse,
    ) -> None:
        admin_api_manager.admin_steps.delete_all_users()

        remaining_users = admin_api_manager.admin_steps.get_all_users()

        assert (
            admin_api_manager.admin_steps.find_user_by_id(
                users=remaining_users,
                user_id=created_user.id,
            )
            is None
        )
        assert (
            admin_api_manager.admin_steps.find_user_by_id(
                users=remaining_users,
                user_id=created_credit_user.id,
            )
            is None
        )

    @pytest.mark.negative
    @pytest.mark.known_bug
    @pytest.mark.destructive
    def test_delete_all_users_without_admin_role(
        self,
        api_manager: ApiManager,
        admin_api_manager: ApiManager,
        created_user: AdminResponse,
        created_credit_user: AdminResponse,
    ) -> None:
        error_response = (
            api_manager.admin_steps.delete_all_users_without_admin_role()
        )

        remaining_users = admin_api_manager.admin_steps.get_all_users()

        assert error_response.error == ErrorMessage.ADMIN_ACCESS_REQUIRED
        assert (
            admin_api_manager.admin_steps.find_user_by_id(
                users=remaining_users,
                user_id=created_user.id,
            )
            is not None
        )
        assert (
            admin_api_manager.admin_steps.find_user_by_id(
                users=remaining_users,
                user_id=created_credit_user.id,
            )
            is not None
        )


class TestDeleteUserById:
    @pytest.mark.positive
    @pytest.mark.destructive
    def test_delete_user_by_id(
        self,
        admin_api_manager: ApiManager,
        created_user: AdminResponse,
    ) -> None:
        admin_api_manager.admin_steps.delete_user_by_id(
            user_id=created_user.id,
        )

        remaining_users = admin_api_manager.admin_steps.get_all_users()

        assert (
            admin_api_manager.admin_steps.find_user_by_id(
                users=remaining_users,
                user_id=created_user.id,
            )
            is None
        )

    @pytest.mark.negative
    @pytest.mark.destructive
    def test_delete_unknown_user(
        self,
        admin_api_manager: ApiManager,
    ) -> None:
        error_response = admin_api_manager.admin_steps.delete_unknown_user(
            user_id=UNKNOWN_USER_ID,
        )

        assert error_response.error == ErrorMessage.USER_NOT_FOUND
