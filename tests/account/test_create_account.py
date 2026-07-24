from http import HTTPStatus

from src.models.account.account_models import AccountResponse


class TestCreateAccount:
    def test_account_create_valid(self, account_service):
        response = account_service.create_account()

        assert response.status_code == HTTPStatus.CREATED

        data = AccountResponse.model_validate(response.json())

        assert data.id > 0
        assert data.balance == 0
        assert data.number.isdigit()
