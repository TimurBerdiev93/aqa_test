from http import HTTPStatus
from typing import TypeVar

from pydantic import BaseModel, ValidationError
from requests import Response
from requests.exceptions import JSONDecodeError

from src.utils.sensitive_data import format_safe_response_body


ResponseModelT = TypeVar("ResponseModelT", bound=BaseModel)


def validate_status(
    response: Response,
    expected_status: int | HTTPStatus,
) -> None:
    expected_status_code = int(expected_status)

    assert response.status_code == expected_status_code, (
        f"Expected HTTP {expected_status_code}, "
        f"got {response.status_code}: "
        f"{format_safe_response_body(response)}"
    )


def validate_response(
    response: Response,
    expected_status: int | HTTPStatus,
    response_model: type[ResponseModelT],
) -> ResponseModelT:
    validate_status(
        response=response,
        expected_status=expected_status,
    )

    try:
        response_data = response.json()
    except JSONDecodeError as error:
        raise AssertionError(
            f"Expected JSON response for {response_model.__name__}, "
            f"got: {format_safe_response_body(response)}"
        ) from error

    try:
        return response_model.model_validate(response_data)
    except ValidationError as error:
        validation_errors = error.errors(
            include_input=False,
            include_url=False,
        )

        raise AssertionError(
            f"Response does not match {response_model.__name__}: "
            f"{validation_errors}"
        ) from error
