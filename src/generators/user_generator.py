from uuid import uuid4


MAX_USERNAME_LENGTH = 15


def generate_username(prefix: str) -> str:
    if not prefix.isascii() or not prefix.isalnum():
        raise ValueError(
            "Username prefix must contain only Latin letters and numbers"
        )

    suffix_length = MAX_USERNAME_LENGTH - len(prefix)

    if suffix_length < 1:
        raise ValueError(
            f"Username prefix must be shorter than {MAX_USERNAME_LENGTH} "
            "characters"
        )

    return f"{prefix}{uuid4().hex[:suffix_length]}"
