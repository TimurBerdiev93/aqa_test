import allure
import pytest


pytestmark = [
    pytest.mark.regression,
    pytest.mark.admin,
]


class TestCreateUser:
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.db
    def test_create_user_valid(self, admin_steps, unique_user_username, user_repository):
        password = "Pasw123!word"
        role = "ROLE_USER"

        data_user = admin_steps.create_user(
            username=unique_user_username,
            password=password,
            role=role
        )

        assert data_user.username == unique_user_username
        assert data_user.id > 0
        assert data_user.role == role
        assert data_user.password
        assert data_user.password != password

        with allure.step(
                f"Проверить созданного пользователя с id={data_user.id} в базе данных"
        ):
            db_user = user_repository.get_by_id(data_user.id)

            assert db_user is not None
            assert db_user.id == data_user.id
            assert db_user.username == data_user.username
            assert db_user.role == data_user.role
            assert db_user.password
            assert db_user.password != password
            assert db_user.deleted_at is None

    @pytest.mark.negative
    @pytest.mark.known_bug
    def test_create_user_duplicate(self, admin_steps, unique_user_username):
        name = unique_user_username
        password = "Pasw123!word"
        role = "ROLE_USER"

        admin_steps.create_user(
            username=name,
            password=password,
            role=role
        )

        error_response = admin_steps.create_user_invalid(
            username=name,
            password=password,
            role=role
        )

    # Backend bug: при создании дубликата юзера, бек возвращает неверный текст ошибки
    # Должно быть: User already exists """
        assert error_response.error == "User already has maximum number of accounts(2)"
