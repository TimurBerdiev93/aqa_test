from requests import Response

from src.clients.build_headers import BuildHeaders
from src.clients.http_client import HttpClient
from src.models.account.account_models_deposit import AccountDepositRequest
from src.models.account.account_models_transfer import AccountTransferRequest


class AccountService:
    def __init__(
        self,
        client: HttpClient,
        token: str | None,
    ) -> None:
        self.client = client
        self.token = token

    def create_account(self) -> Response:
        return self.client.post(
            path="/api/account/create",
            headers=BuildHeaders.build(self.token),
        )

    def account_deposit(
        self,
        payload: AccountDepositRequest | dict[str, object],
    ) -> Response:
        return self.client.post(
            path="/api/account/deposit",
            data=payload,
            headers=BuildHeaders.build(self.token),
        )

    def account_transfer(
        self,
        payload: AccountTransferRequest | dict[str, object],
    ) -> Response:
        return self.client.post(
            path="/api/account/transfer",
            data=payload,
            headers=BuildHeaders.build(self.token),
        )

    def get_transactions_to_id(
        self,
        account_id: int,
    ) -> Response:
        return self.client.get(
            path=f"/api/account/transactions/{account_id}",
            headers=BuildHeaders.build(self.token),
        )

