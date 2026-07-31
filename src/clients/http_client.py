from collections.abc import Mapping

import requests
from pydantic import BaseModel
from requests import Response

from src.config import settings
from src.reporting.http_reporting import (
    attach_request,
    report_response,
)


class HttpClient:
    def __init__(
        self,
        base_url: str,
    ) -> None:
        self.base_url = base_url
        self.session = requests.Session()

    def close(self) -> None:
        self.session.close()

    def get(
        self,
        path: str,
        headers: Mapping[str, str] | None = None,
        params: Mapping[str, object] | None = None,
        timeout: float = settings.request_timeout,
    ) -> Response:
        url = f"{self.base_url}{path}"
        attach_request(
            method="GET",
            url=url,
            body=params,
        )

        response = self.session.get(
            url,
            params=params,
            headers=headers,
            timeout=timeout,
        )

        report_response(
            method="GET",
            path=path,
            response=response,
        )

        return response

    def post(
        self,
        path: str,
        data: BaseModel | Mapping[str, object] | None = None,
        headers: Mapping[str, str] | None = None,
        timeout: float = settings.request_timeout,
    ) -> Response:
        if isinstance(data, BaseModel):
            payload = data.model_dump(by_alias=True)
        else:
            payload = data
        url = f"{self.base_url}{path}"
        attach_request(
            method="POST",
            url=url,
            body=payload,
        )
        response = self.session.post(
            url,
            json=payload,
            headers=headers,
            timeout=timeout,
        )

        report_response(
            method="POST",
            path=path,
            response=response,
        )

        return response

    def delete(
        self,
        path: str,
        headers: Mapping[str, str] | None = None,
        params: Mapping[str, object] | None = None,
        timeout: float = settings.request_timeout,
    ) -> Response:
        url = f"{self.base_url}{path}"
        attach_request(
            method="DELETE",
            url=url,
            body=params,
        )
        response = self.session.delete(
            url,
            params=params,
            headers=headers,
            timeout=timeout,
        )

        report_response(
            method="DELETE",
            path=path,
            response=response,
        )

        return response
