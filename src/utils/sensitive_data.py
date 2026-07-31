import json
from typing import Any

from requests import Response
from requests.exceptions import JSONDecodeError


MASKED_VALUE = "***"
MAX_RESPONSE_PREVIEW_LENGTH = 500
SENSITIVE_FIELDS = frozenset(
    {
        "password",
        "token",
        "access_token",
        "refresh_token",
    }
)


def mask_sensitive_data(data: Any) -> Any:
    if isinstance(data, dict):
        return {
            key: (
                MASKED_VALUE
                if isinstance(key, str)
                and key.casefold() in SENSITIVE_FIELDS
                else mask_sensitive_data(value)
            )
            for key, value in data.items()
        }

    if isinstance(data, list):
        return [
            mask_sensitive_data(item)
            for item in data
        ]

    return data


def get_safe_response_body(response: Response) -> Any:
    try:
        response_body = response.json()
    except JSONDecodeError:
        return {
            "body_type": "non-json",
            "length_bytes": len(response.content),
        }

    return mask_sensitive_data(response_body)


def format_safe_response_body(
    response: Response,
    max_length: int = MAX_RESPONSE_PREVIEW_LENGTH,
) -> str:
    safe_body = get_safe_response_body(response)
    serialized_body = json.dumps(
        safe_body,
        ensure_ascii=False,
        default=str,
    )

    if len(serialized_body) <= max_length:
        return serialized_body

    return (
        f"{serialized_body[:max_length]}"
        f"... <truncated; total_chars={len(serialized_body)}>"
    )
