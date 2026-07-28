import allure
import pytest


pytestmark = [
    pytest.mark.regression,
    pytest.mark.account,
]


class TestCreateAccount:
    @allure.title("Успешное создание банковского счета")
    @pytest.mark.smoke
    @pytest.mark.positive
    @pytest.mark.db
    def test_account_create_valid(self, account_steps, account_repository):
        data = account_steps.create_account()

        assert data.id > 0
        assert data.balance == 0
        assert data.number.isdigit()

        with allure.step(
                f"Проверить созданный счёт с id={data.id} в базе данных"
        ):
            db_account = account_repository.get_by_id(data.id)

            assert db_account is not None
            assert db_account.id == data.id
            assert db_account.balance == 0
            assert db_account.number == data.number

# Invalid create account by token
    @pytest.mark.negative
    def test_account_invalid(self, invalid_account_steps):
        error = invalid_account_steps.created_invalid_account()

        assert error.code == 401
        assert error.message == "Invalid JWT Token"
