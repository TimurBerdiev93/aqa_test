import requests
from pydantic import BaseModel
from requests import Response


class HttpClient:
    def __init__(self, base_url: str) -> None:
        self.base_url = base_url

    def get(self, path: str, headers=None, params=None, timeout=(3, 10)) -> Response:
        response = requests.get(
            f"{self.base_url}{path}",
            headers=headers,
            params=params,
            timeout=timeout
        )
        return response

    def post(self, path: str, data: BaseModel | dict | None = None, headers=None, timeout=10) -> Response:
        if isinstance(data, BaseModel):
            payload = data.model_dump(by_alias=True)
        else:
            payload = data
        response = requests.post(
            f"{self.base_url}{path}",
            json=payload,
            headers=headers,
            timeout=timeout
        )
        return response

    def delete(self, path: str, headers=None, params=None, timeout=(3, 10)) -> Response:
        return requests.delete(
            f"{self.base_url}{path}",
            headers=headers,
            params=params,
            timeout=timeout
        )
