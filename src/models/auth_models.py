from pydantic import BaseModel, ConfigDict, Field


class LoginRequest(BaseModel):
    model_config = ConfigDict(strict=True)
    username: str
    password: str = Field(repr=False)


class LoginUser(BaseModel):
    username: str
    role: str


class LoginResponse(BaseModel):
    token: str
    user: LoginUser

