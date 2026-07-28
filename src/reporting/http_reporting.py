import requests
import json
import allure
import logging

from requests import Response
from typing import Any


logger = logging.getLogger(__name__)

SENSITIVE_FIELDS = {
    "password",
    "token",
    "access_token",
    "refresh_token"
}


def mask_sensitive_data(data: Any) -> Any:
    if isinstance(data, dict):
        result = {}

        for key, value in data.items():
            if key.lower() in SENSITIVE_FIELDS:
                result[key] = "***"
            else:
                result[key] = mask_sensitive_data(value)
        return result

    if isinstance(data, list):
        return [
            mask_sensitive_data(item)
            for item in data
        ]
    return data


def attach_request(method: str, url: str, body=None) -> None:
    request_data = {
        "method": method,
        "url": url,
        "body": mask_sensitive_data(body)
    }

    allure.attach(
        json.dumps(
            request_data,
            ensure_ascii=False,
            indent=2,
            default=str
        ),
        name="HTTP Request",
        attachment_type=allure.attachment_type.JSON
    )


def attach_response(response: Response) -> None:
    try:
        response_body = response.json()
    except requests.exceptions.JSONDecodeError:
        response_body = response.text

    response_data = {
        "status_code": response.status_code,
        "body": mask_sensitive_data(response_body)
    }

    allure.attach(
        json.dumps(
            response_data,
            ensure_ascii=False,
            indent=2,
            default=str
        ),
        name="HTTP Response",
        attachment_type=allure.attachment_type.JSON
    )


def report_response(method: str, path: str, response: Response) -> None:
    duration_ms = response.elapsed.total_seconds() * 1000

    logger.info(
        "%s %s -> %s, %.0f ms",
        method,
        path,
        response.status_code,
        duration_ms
    )

    attach_response(response)

