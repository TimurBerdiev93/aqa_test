import pytest


pytestmark = [
    pytest.mark.regression,
    pytest.mark.admin,
]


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

