import json
import logging
from typing import Any

import allure
from requests import Response

from src.utils.sensitive_data import (
    get_safe_response_body,
    mask_sensitive_data,
)

logger = logging.getLogger(__name__)


def attach_request(
    method: str,
    url: str,
    body: Any = None,
) -> None:
    request_data = {
        "method": method,
        "url": url,
        "body": mask_sensitive_data(body),
    }

    allure.attach(
        json.dumps(
            request_data,
            ensure_ascii=False,
            indent=2,
            default=str,
        ),
        name="HTTP Request",
        attachment_type=allure.attachment_type.JSON,
    )


def attach_response(response: Response) -> None:
    response_data = {
        "status_code": response.status_code,
        "body": get_safe_response_body(response),
    }

    allure.attach(
        json.dumps(
            response_data,
            ensure_ascii=False,
            indent=2,
            default=str,
        ),
        name="HTTP Response",
        attachment_type=allure.attachment_type.JSON,
    )


def report_response(
    method: str,
    path: str,
    response: Response,
) -> None:
    duration_ms = response.elapsed.total_seconds() * 1000

    logger.info(
        "%s %s -> %s, %.0f ms",
        method,
        path,
        response.status_code,
        duration_ms,
    )

    attach_response(response)
