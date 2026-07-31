from enum import StrEnum


class ErrorMessage(StrEnum):
    INVALID_CREDENTIALS = "Invalid credentials"
    PASSWORD_MUST_BE_NON_EMPTY = (
        'The key "password" must be a non-empty string.'
    )
    USERNAME_MUST_BE_NON_EMPTY = (
        'The key "username" must be a non-empty string.'
    )
    MISSING_USERNAME_OR_PASSWORD = "Missing username or password"

    INVALID_JWT_TOKEN = "Invalid JWT Token"
    INVALID_DEPOSIT_AMOUNT = "Amount must be between 1000 and 9000"

    DUPLICATE_USER_KNOWN_BUG = (
        "User already has maximum number of accounts(2)"
    )
    ADMIN_ACCESS_REQUIRED = "Forbidden: Admin access required"
    USER_NOT_FOUND = "User not found"
    CREDIT_ROLE_REQUIRED = "Forbidden: ROLE_CREDIT access required"


def insufficient_funds_message(
    current_balance: float,
    required_amount: float,
) -> str:
    return (
        "Insufficient funds. "
        f"Current balance: {current_balance:.2f}, "
        f"required: {required_amount:.2f}"
    )


def account_not_found_message(
    account_id: int,
    user_id: int,
) -> str:
    return (
        f"Account {account_id} not found "
        f"or does not belong to userId {user_id}"
    )


def insufficient_credit_repay_message(
    credit_balance: float,
) -> str:
    return (
        "The amount is not enough. "
        f"Credit balance: {credit_balance:g}"
    )
