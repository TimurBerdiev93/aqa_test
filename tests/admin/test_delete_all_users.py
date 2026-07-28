import pytest


pytestmark = [
    pytest.mark.regression,
    pytest.mark.admin,
    pytest.mark.destructive,
]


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


