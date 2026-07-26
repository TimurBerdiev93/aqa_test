from pydantic import BaseModel, RootModel, ConfigDict


class User(BaseModel):
    model_config = ConfigDict(strict=True)
    id: int
    username: str
    role: str


class UserListResponse(RootModel[list[User]]):
    pass
