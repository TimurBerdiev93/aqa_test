from http import HTTPStatus

from src.models.account_models import AccountResponse


def test_account_create(account_service):
    response = account_service.create_account()

    print(response.text)

    assert response.status_code == HTTPStatus.CREATED

    data = AccountResponse.model_validate(response.json())

    assert data.id > 0
    assert data.balance == 0
    assert data.number.isdigit()
