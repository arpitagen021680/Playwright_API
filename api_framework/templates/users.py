from typing import Any

from playwright.sync_api import APIResponse

from api_framework.http_client import HttpClient


class UsersApi:
    """Reusable requests for the users API resource."""

    def __init__(self, client: HttpClient) -> None:
        self._client = client

    def get_users(
        self,
        *,
        params: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
    ) -> APIResponse:
        return self._client.get("/users", params=params, headers=headers)