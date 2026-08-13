from dataclasses import dataclass, field

from src.config import settings
from src.generators.user_generator import generate_username
from src.test_data.error_messages import ErrorMessage


@dataclass(frozen=True, slots=True)
class LoginErrorCase:
    case_id: str
    payload: dict[str, object] = field(repr=False)
    expected_error: str


INVALID_CREDENTIAL_CASES = (
    LoginErrorCase(
        case_id="wrong_password",
        payload={
            "username": settings.admin_username,
            "password": "WrongPassword!123",
        },
        expected_error=ErrorMessage.INVALID_CREDENTIALS,
    ),
    LoginErrorCase(
        case_id="unknown_username",
        payload={
            "username": generate_username(prefix="unknown"),
            "password": settings.admin_password.get_secret_value(),
        },
        expected_error=ErrorMessage.INVALID_CREDENTIALS,
    ),
    LoginErrorCase(
        case_id="unknown_credentials",
        payload={
            "username": generate_username(prefix="unknown"),
            "password": "WrongPassword!123",
        },
        expected_error=ErrorMessage.INVALID_CREDENTIALS,
    ),
)


EMPTY_LOGIN_FIELD_CASES = (
    LoginErrorCase(
        case_id="empty_password",
        payload={
            "username": settings.admin_username,
            "password": "",
        },
        expected_error=ErrorMessage.PASSWORD_MUST_BE_NON_EMPTY,
    ),
    LoginErrorCase(
        case_id="empty_username",
        payload={
            "username": "",
            "password": "ValidPassword!1",
        },
        expected_error=ErrorMessage.USERNAME_MUST_BE_NON_EMPTY,
    ),
    LoginErrorCase(
        case_id="empty_username_and_password",
        payload={
            "username": "",
            "password": "",
        },
        expected_error=ErrorMessage.USERNAME_MUST_BE_NON_EMPTY,
    ),
)


MISSING_LOGIN_FIELD_CASES = (
    LoginErrorCase(
        case_id="missing_password",
        payload={
            "username": settings.admin_username,
        },
        expected_error=ErrorMessage.MISSING_USERNAME_OR_PASSWORD,
    ),
    LoginErrorCase(
        case_id="missing_username",
        payload={
            "password": "ValidPassword2!",
        },
        expected_error=ErrorMessage.MISSING_USERNAME_OR_PASSWORD,
    ),
    LoginErrorCase(
        case_id="missing_username_and_password",
        payload={},
        expected_error=ErrorMessage.MISSING_USERNAME_OR_PASSWORD,
    ),
)


INVALID_LOGIN_FIELD_TYPE_CASES = (
    LoginErrorCase(
        case_id="invalid_password_type_int",
        payload={
            "username": settings.admin_username,
            "password": 123456,
        },
        expected_error=ErrorMessage.PASSWORD_MUST_BE_NON_EMPTY,
    ),
    LoginErrorCase(
        case_id="invalid_password_type_none",
        payload={
            "username": settings.admin_username,
            "password": None,
        },
        expected_error=ErrorMessage.PASSWORD_MUST_BE_NON_EMPTY,
    ),
    LoginErrorCase(
        case_id="invalid_username_type_int",
        payload={
            "username": 1234,
            "password": "123456",
        },
        expected_error=ErrorMessage.USERNAME_MUST_BE_NON_EMPTY,
    ),
)
