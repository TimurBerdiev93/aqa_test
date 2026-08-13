from pydantic import BaseModel, ConfigDict, Field


class Credit(BaseModel):
    model_config = ConfigDict(strict=True, validate_by_name=True, validate_by_alias=True)
    credit_id: int = Field(alias="creditId")
    account_id: int = Field(alias="accountId")
    amount: float
    term_months: int = Field(alias="termMonths")
    balance: float
    created_at: str = Field(alias="createdAt")


class CreditHistoryResponse(BaseModel):
    model_config = ConfigDict(strict=True, validate_by_name=True, validate_by_alias=True)
    user_id: int = Field(alias="userId")
    credits: list[Credit]


