# Playwright API Automation

Python API automation framework using pytest and Playwright's `APIRequestContext`.

## Run

Install dependencies and run the API tests:

```powershell
.\venv2\Scripts\python.exe -m pip install -r requirements.txt
.\venv2\Scripts\python.exe -m pytest
```

The tests call `GET https://fake-json-api.mock.beeceptor.com/users` and verify the response status and response time. The default response-time limit is 5000 ms.

## Configuration

- `API_BASE_URL` changes the API host.
- `API_MAX_RESPONSE_TIME_MS` changes the response-time limit.

## Framework layout

- `api_framework/http_client.py`: generic GET, POST, PUT, and DELETE methods.
- `api_framework/templates/`: endpoint-specific request templates.
- `api_framework/utils/`: shared test helpers.
- `tests/`: pytest fixtures and API tests.
- `reports/`: generated self-contained HTML report at `api-report.html`.