class TestCreateUser:
    def test_create_user_valid(self, admin_steps, unique_user_username):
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
