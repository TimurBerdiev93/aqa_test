from pydantic import BaseModel, ConfigDict, Field


class CreditRepayRequest(BaseModel):
    model_config = ConfigDict(strict=True, validate_by_name=True, validate_by_alias=True)
    credit_id: int = Field(alias="creditId")
    account_id: int = Field(alias="accountId")
    amount: float


class CreditRepayResponse(BaseModel):
    model_config = ConfigDict(strict=True, validate_by_name=True, validate_by_alias=True)
    credit_id: int = Field(alias="creditId")
    amount_deposit: float = Field(alias="amountDeposited")
