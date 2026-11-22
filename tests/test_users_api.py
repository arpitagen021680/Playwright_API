import os

from api_framework.templates.users import UsersApi
from api_framework.utils.timing import measure_execution_time


def test_get_users_returns_200(users_api: UsersApi) -> None:
    response = users_api.get_users()

    assert response.status == 200


def test_get_users_completes_within_time_limit(users_api: UsersApi) -> None:
    response, elapsed_ms = measure_execution_time(users_api.get_users)
    max_response_time_ms = float(os.getenv("API_MAX_RESPONSE_TIME_MS", "5000"))

    assert response.status == 200
    assert elapsed_ms < max_response_time_ms, (
        f"GET /users took {elapsed_ms:.2f} ms; "
        f"the configured limit is {max_response_time_ms:.2f} ms"
    )