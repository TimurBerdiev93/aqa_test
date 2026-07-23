from pydantic import BaseModel


class AccountResponse(BaseModel):
    id: int
    number: str
    balance: float

