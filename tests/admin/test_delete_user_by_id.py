import pytest


pytestmark = [
    pytest.mark.regression,
    pytest.mark.admin,
    pytest.mark.destructive,
]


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

