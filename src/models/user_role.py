from enum import StrEnum


class UserRole(StrEnum):
    ADMIN = "ROLE_ADMIN"
    USER = "ROLE_USER"
    CREDIT_SECRET = "ROLE_CREDIT_SECRET"
