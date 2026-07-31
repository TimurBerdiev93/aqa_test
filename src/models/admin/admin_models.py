from pydantic import BaseModel, ConfigDict, Field


class AdminRequest(BaseModel):
    model_config = ConfigDict(strict=True)
    username: str
    password: str = Field(repr=False)
    role: str


class AdminResponse(BaseModel):
    model_config = ConfigDict(strict=True)
    id: int
    username: str
    password: str = Field(repr=False)
    role: str
