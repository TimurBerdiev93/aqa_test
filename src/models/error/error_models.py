from pydantic import BaseModel, ConfigDict


class ErrorResponse(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    error: str


class UnauthorizedErrorResponse(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    code: int
    message: str


class ProblemDetailsResponse(BaseModel):
    model_config = ConfigDict(
        strict=True,
        extra="ignore"
    )

    type: str
    title: str
    status: int
    detail: str
