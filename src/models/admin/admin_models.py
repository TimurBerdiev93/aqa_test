from pydantic import BaseModel, ConfigDict


class AdminRequest(BaseModel):
    model_config = ConfigDict(strict=True)
    username: str
    password: str
    role: str


class AdminResponse(BaseModel):
    model_config = ConfigDict(strict=True)
    id: int
    username: str
    password: str
    role: str
