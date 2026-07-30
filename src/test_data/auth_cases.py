from dataclasses import dataclass
from src.config import settings


@dataclass(frozen=True, slots=True)
class LoginErrorCase:
    case_id: str
    payload: dict[str, object]
    expected_error: str


INVALID_CREDENTIAL_CASES = (
    LoginErrorCase(
        case_id="wrong_password",
        payload={
            "username": settings.admin_username,
            "password": "WrongPassword!123",
        },
        expected_error="Invalid credentials",
        ),
    LoginErrorCase(
        case_id="unknown_credentials",
        payload={
            "username": "unknown_user",
            "password": "WrongPassword!123",
        },
        expected_error="Invalid credentials",
    ),
)


EMPTY_LOGIN_FIELD_CASES = (
    LoginErrorCase(
        case_id="empty_password",
        payload={
            "username": settings.admin_username,
            "password": "",
        },
        expected_error='The key "password" must be a non-empty string.'

    ),
    LoginErrorCase(
        case_id="empty_username",
        payload={
            "username": "",
            "password": "ValidPassword!1",
        },
        expected_error='The key "username" must be a non-empty string.',
    ),
    LoginErrorCase(
        case_id="empty_username_and_password",
        payload={
            "username": "",
            "password": "",
        },
        expected_error='The key "username" must be a non-empty string.',
        ),
    )


MISSING_LOGIN_FIELD_CASES = (
    LoginErrorCase(
        case_id="missing_password",
        payload={
            "username": settings.admin_username
        },
        expected_error="Missing username or password"
    ),
    LoginErrorCase(
        case_id="missing_username",
        payload={
            "password": "ValidPassword2!"
        },
        expected_error="Missing username or password"
    ),
    LoginErrorCase(
        case_id="missing_username_and_password",
        payload={},
        expected_error="Missing username or password"
    ),
)


INVALID_LOGIN_FIELD_TYPE_CASES = (
    LoginErrorCase(
        case_id="invalid_password_type_int",
        payload={
            "username": settings.admin_username,
            "password": 123456
        },
        expected_error='The key "password" must be a non-empty string.'
    ),
    LoginErrorCase(
        case_id="invalid_password_type_none",
        payload={
            "username": settings.admin_username,
            "password": None
        },
        expected_error='The key "password" must be a non-empty string.'
    ),
    LoginErrorCase(
        case_id="invalid_username_type_int",
        payload={
            "username": 1234,
            "password": "123456"
        },
        expected_error='The key "username" must be a non-empty string.'
    ),
)