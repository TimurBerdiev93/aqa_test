from pydantic import BaseModel, ConfigDict, Field


class AccountTransferRequest(BaseModel):
    model_config = ConfigDict(strict=True, validate_by_name=True, validate_by_alias=True)
    from_account_id: int = Field(alias="fromAccountId")
    to_account_id: int = Field(alias="toAccountId")
    amount: float


class AccountTransferResponse(BaseModel):
    model_config = ConfigDict(strict=True, validate_by_name=True, validate_by_alias=True)
    from_account_id: int = Field(alias="fromAccountId")
    to_account_id: int = Field(alias="toAccountId")
    from_account_id_balance: float = Field(alias="fromAccountIdBalance")
