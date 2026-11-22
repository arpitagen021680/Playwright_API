from typing import Any

from playwright.sync_api import APIRequestContext, APIResponse


class HttpClient:
    """Thin wrapper exposing common HTTP methods for API tests."""

    def __init__(self, request_context: APIRequestContext) -> None:
        self._request_context = request_context

    def request(self, method: str, url: str, **kwargs: Any) -> APIResponse:
        return self._request_context.fetch(url, method=method.upper(), **kwargs)

    def get(self, url: str, **kwargs: Any) -> APIResponse:
        return self.request("GET", url, **kwargs)

    def post(self, url: str, **kwargs: Any) -> APIResponse:
        return self.request("POST", url, **kwargs)

    def put(self, url: str, **kwargs: Any) -> APIResponse:
        return self.request("PUT", url, **kwargs)

    def delete(self, url: str, **kwargs: Any) -> APIResponse:
        return self.request("DELETE", url, **kwargs)