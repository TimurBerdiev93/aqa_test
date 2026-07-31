from src.clients.http_client import HttpClient
from src.services.account_service import AccountService
from src.services.admin_service import AdminService
from src.services.auth_service import AuthService
from src.services.credit_service import CreditService
from src.steps.account_steps import AccountSteps
from src.steps.admin_steps import AdminSteps
from src.steps.api_manager import ApiManager
from src.steps.auth_steps import AuthSteps
from src.steps.credit_steps import CreditSteps


def build_api_manager(
    client: HttpClient,
    token: str | None,
) -> ApiManager:
    return ApiManager(
        auth_steps=AuthSteps(
            AuthService(client=client)
        ),
        admin_steps=AdminSteps(
            AdminService(client=client, token=token),
        ),
        account_steps=AccountSteps(
            AccountService(client=client, token=token),
        ),
        credit_steps=CreditSteps(
            CreditService(client=client, token=token),
        ),
    )
