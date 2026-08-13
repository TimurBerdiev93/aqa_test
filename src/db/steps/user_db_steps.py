import allure

from src.db.repositories.user_repository import UserRepository
from src.models.admin.admin_models import AdminResponse


class UserDbSteps:
    def __init__(
        self,
        user_repository: UserRepository,
    ) -> None:
        self.user_repository = user_repository

    def assert_user_created(
        self,
        user: AdminResponse,
        raw_password: str,
    ) -> None:
        with allure.step(
            "Проверить созданного пользователя в базе данных"
        ):
            db_user = self.user_repository.get_by_id(user.id)

            assert db_user is not None
            assert db_user.id == user.id
            assert db_user.username == user.username
            assert db_user.role == user.role
            assert db_user.password
            assert db_user.password != raw_password
            assert db_user.deleted_at is None
