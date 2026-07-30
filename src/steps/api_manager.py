from src.steps.auth_steps import AuthSteps
from src.steps.admin_steps import AdminSteps
from src.steps.account_steps import AccountSteps
from src.steps.credit_steps import CreditSteps


class ApiManager:
    def __init__(
            self,
            auth_steps: AuthSteps,
            admin_steps: AdminSteps,
            account_steps: AccountSteps,
            credit_steps: CreditSteps
    ) -> None:
        self.auth_steps = auth_steps
        self.admin_steps = admin_steps
        self.account_steps = account_steps
        self.credit_steps = credit_steps




