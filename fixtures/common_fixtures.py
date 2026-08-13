from collections.abc import Generator

import pytest

from src.clients.http_client import HttpClient
from src.config import settings


@pytest.fixture
def http_client() -> Generator[HttpClient, None, None]:
    client = HttpClient(base_url=settings.api_base_url)

    yield client

    client.close()
