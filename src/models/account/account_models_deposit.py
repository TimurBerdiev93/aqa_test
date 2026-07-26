from pydantic import BaseModel, ConfigDict, Field


class AccountDepositRequest(BaseModel):
    model_config = ConfigDict(strict=True, validate_by_name=True, validate_by_alias=True)
    account_id: int = Field(alias="accountId")
    amount: float


class AccountDepositResponse(BaseModel):
    model_config = ConfigDict(strict=True, validate_by_name=True, validate_by_alias=True)
    account_id: int = Field(alias="id")
    balance: float
