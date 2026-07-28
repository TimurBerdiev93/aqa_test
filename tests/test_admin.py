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


class TestAllUsers:
    @pytest.mark.smoke
    @pytest.mark.positive
    def test_get_all_users(self, admin_steps, unique_user_username, unique_credit_username):
        created_user = admin_steps.create_user(
            username=unique_user_username,
            password="Pasw!2ord",
            role="ROLE_USER"
        )

        created_credit_user = admin_steps.create_user(
            username=unique_credit_username,
            password="Passw!21ord",
            role="ROLE_CREDIT_SECRET"
        )

        users_response = admin_steps.get_all_users()

        found_user = next(
            current_user
            for current_user in users_response.root
            if current_user.id == created_user.id
        )

        found_credit_user = next(
            current_user
            for current_user in users_response.root
            if current_user.id == created_credit_user.id
        )

        assert found_user.username == created_user.username
        assert found_user.role == created_user.role

        assert found_credit_user.username == created_credit_user.username
        assert found_credit_user.role == created_credit_user.role

    @pytest.mark.negative
    @pytest.mark.known_bug
    def test_get_all_users_invalid(self, user_steps):
        error_response = user_steps.get_all_users_invalid()

        assert error_response.error == "Forbidden: Admin access required"


class TestDeleteAllUsers:
    @pytest.mark.positive
    def test_delete_all_users(self, admin_steps, unique_user_username, unique_credit_username):
        password_user = "Pas123!word"
        role_user = "ROLE_USER"
        password_credit_user = "Passw!21ord"
        role_credit_user = "ROLE_CREDIT_SECRET"
        created_user = admin_steps.create_user(
            username=unique_user_username,
            password=password_user,
            role=role_user
        )

        created_credit_user = admin_steps.create_user(
            username=unique_credit_username,
            password=password_credit_user,
            role=role_credit_user
        )

        admin_steps.delete_all_users()

        users_response = admin_steps.get_all_users()

        deleted_ids = {
            created_user.id,
            created_credit_user.id
        }

        remaining_ids = {current_user.id for current_user in users_response.root}

        assert deleted_ids.isdisjoint(remaining_ids)

    @pytest.mark.negative
    def test_delete_all_users_invalid(self, admin_steps, user_steps, created_user, unique_credit_username):
        password_credit_user = "Passw!21ord"
        role_credit_user = "ROLE_CREDIT_SECRET"

        created_user_2 = admin_steps.create_user(
            username=unique_credit_username,
            password=password_credit_user,
            role=role_credit_user
        )

        error_response = user_steps.delete_all_users_invalid()

        assert error_response.error == "Forbidden: Admin access required"

        response = admin_steps.get_all_users()

        existing_user_ids = {
            current_user.id for current_user in response.root
        }

        assert created_user.id in existing_user_ids
        assert created_user_2.id in existing_user_ids


class TestDeleteUserById:
    @pytest.mark.positive
    def test_delete_user_by_id(self, admin_steps, unique_user_username):
        created_user = admin_steps.create_user(
            username=unique_user_username,
            password="Pasw!2ord",
            role="ROLE_USER"
        )

        admin_steps.delete_user_by_id(created_user.id)

        data = admin_steps.get_all_users()

        assert all(current_user.id != created_user.id for current_user in data.root)

    @pytest.mark.negative
    def test_delete_user_by_id_invalid(self, user_steps, admin_steps):
        user_id = 909878
        error_response = admin_steps.delete_user_by_id_invalid(user_id)

        assert error_response.error == "User not found"
