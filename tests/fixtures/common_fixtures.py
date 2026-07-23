import pytest
from src.clients.http_client import HttpClient


@pytest.fixture
def http_client() -> HttpClient:
    return HttpClient(base_url="http://localhost:4111")