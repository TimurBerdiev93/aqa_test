class TestCreateAccount:
    def test_account_create_valid(self, account_steps):
        data = account_steps.create_account()

        assert data.id > 0
        assert data.balance == 0
        assert data.number.isdigit()

# Invalid create account by token
    def test_account_invalid(self, invalid_account_steps):
        error = invalid_account_steps.created_invalid_account()

        assert error.code == 401
        assert error.message == "Invalid JWT Token"
