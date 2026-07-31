from requests import Response

from src.clients.build_headers import BuildHeaders
from src.clients.http_client import HttpClient
from src.models.credit.credit_models import CreditRequest
from src.models.credit.credit_models_repay import CreditRepayRequest


class CreditService:
    def __init__(
        self,
        client: HttpClient,
        token: str | None,
    ) -> None:
        self.client = client
        self.token = token

    def create_credit(
        self,
        credit_data: CreditRequest | dict[str, object],
    ) -> Response:
        return self.client.post(
            path="/api/credit/request",
            data=credit_data,
            headers=BuildHeaders.build(self.token),
        )

    def credit_repay(
        self,
        credit_data: CreditRepayRequest | dict[str, object],
    ) -> Response:
        return self.client.post(
            path="/api/credit/repay",
            data=credit_data,
            headers=BuildHeaders.build(self.token),
        )

    def credit_all_history(self) -> Response:
        return self.client.get(
            path="/api/credit/history",
            headers=BuildHeaders.build(self.token),
        )
