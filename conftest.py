import os
from pathlib import Path
from typing import Generator

import pytest
from playwright.sync_api import Playwright

from api_framework.http_client import HttpClient
from api_framework.templates.users import UsersApi


@pytest.fixture(scope="session")
def api_base_url() -> str:
    return os.getenv("API_BASE_URL", "https://fake-json-api.mock.beeceptor.com").rstrip("/")


@pytest.fixture
def api_client(playwright: Playwright, api_base_url: str) -> Generator[HttpClient, None, None]:
    request_context = playwright.request.new_context(base_url=api_base_url)
    yield HttpClient(request_context)
    request_context.dispose()


@pytest.fixture
def users_api(api_client: HttpClient) -> UsersApi:
    return UsersApi(api_client)


def pytest_configure() -> None:
    Path("reports").mkdir(exist_ok=True)