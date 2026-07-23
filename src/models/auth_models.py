from pydantic import BaseModel, ConfigDict


class LoginRequest(BaseModel):
    model_config = ConfigDict(strict=True)
    username: str
    password: str


class LoginUser(BaseModel):
    username: str
    role: str


class LoginResponse(BaseModel):
    token: str
    user: LoginUser


class LoginErrorResponse(BaseModel):
    error: str
