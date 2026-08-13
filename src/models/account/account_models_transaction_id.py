from pydantic import BaseModel, ConfigDict, Field


class Transaction(BaseModel):
    model_config = ConfigDict(strict=True, validate_by_name=True, validate_by_alias=True)
    transaction_id: int = Field(alias="transactionId")
    type: str
    amount: float
    from_account_id: int | None = Field(alias="fromAccountId")
    to_account_id: int = Field(alias="toAccountId")
    created_at: str = Field(alias="createdAt")


class AccountTransactionIdResponse(BaseModel):
    model_config = ConfigDict(strict=True)
    id: int
    number: str
    balance: float
    transactions: list[Transaction]
