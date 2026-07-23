from pydantic import BaseModel, ConfigDict, Field


class CreditRequest(BaseModel):
    model_config = ConfigDict(strict=True, validate_by_name=True, validate_by_alias=True)
    account_id: int = Field(alias="accountId")
    amount: float
    term_months: int = Field(alias="termMonths")


class CreditResponse(BaseModel):
    model_config = ConfigDict(strict=True, validate_by_name=True, validate_by_alias=True)
    account_id: int = Field(alias="accountId")
    amount: float
    term_months: int = Field(alias="termMonths")
    balance: float
    credit_id: int = Field(alias="creditId")
