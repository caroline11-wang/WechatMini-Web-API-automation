---
name: api-automation-test
description: Builds a Python API automation framework using layered actions, BDD (pytest-bdd/Cucumber syntax), and Allure reporting, designed to share a common core with the UI automation stack.
allowed-tools: Bash(python:*|pip:*|pytest:*|allure:*)
---

# API Automation (Python + BDD + Allure)

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install pytest pytest-bdd requests allure-pytest python-dotenv
pytest -m api --alluredir=artifacts/allure
allure serve artifacts/allure
```

## Shared-core design (UI + API)

- **Common core**: utilities, config, data loading, logging, reporting hooks, and assertions are shared.
- **API-specific layers** live in their own folders, separate from UI features and steps.

## Cross-language reuse (TypeScript E2E → Python API)

When the UI/E2E framework is in TypeScript (e.g., miniprogram-automator), reuse the existing Python API code without rewriting by exposing **Python task CLIs** and invoking them from TS via child processes.

- **Pattern**: TypeScript runs a Python CLI command (JSON in / JSON out).
- **Scope**: data preparation, cleanup, seeding, env validation, fixtures.
- **Benefits**: no duplication of API logic; reuses `api/services` and `core` utilities.

### Concurrency & isolation

For **shared external resources** (DBs, shared test accounts, shared datasets), ensure:

- **Data isolation** per test (unique IDs / namespaces / tenant keys), or
- **Locks / leases** around the Python task execution to avoid conflicts.


## Layered architecture

1. **Action layer (low-level API actions)**
   - Wrap HTTP methods: `get`, `post`, `put`, `delete`, `patch`.
   - Centralize retries, auth headers, timeouts, and error handling.
2. **Service/Glue layer**
   - Implements business flows that combine multiple API calls.
   - Loads data/config and composes action layer calls.
3. **BDD feature layer**
   - `*.feature` files define Given/When/Then scenarios.
   - Step definitions bind Gherkin to service methods.


## Reference structure (shared with UI framework)

```text
project/
├── core/
│   ├── config/
│   ├── data/
│   ├── logging/
│   ├── assertions/
│   └── reporting/
├── api/
│   ├── actionlayer/
│   │   ├── __init__.py
│   │   └── http.py
│   ├── services/
│   │   └── order_service.py
│   ├── tasks/
│   │   └── cli.py
│   ├── features/
│   │   ├── order_api.feature
│   │   └── steps/
│   │       └── order_api_steps.py
│   └── tests/
│       └── conftest.py
├── ui/
│   └── ... (UI layers live here)
└── pyproject.toml / requirements.txt
```


## Sample snippets

### Action layer (HTTP)

```python
# api/actionlayer/http.py
import requests

class HttpClient:
    def __init__(self, base_url: str, headers: dict | None = None):
        self.base_url = base_url.rstrip("/")
        self.headers = headers or {}

    def get(self, path: str, **kwargs):
        return requests.get(f"{self.base_url}/{path.lstrip('/')}", headers=self.headers, **kwargs)

    def post(self, path: str, json=None, **kwargs):
        return requests.post(f"{self.base_url}/{path.lstrip('/')}", headers=self.headers, json=json, **kwargs)
```

### Service/Glue

```python
# api/services/order_service.py
from api.actionlayer.http import HttpClient
from core.config import settings

class OrderService:
    def __init__(self):
        self.client = HttpClient(settings.api_base_url, headers=settings.auth_headers())

    def create_order(self, payload: dict):
        return self.client.post("/orders", json=payload)
```

### Task CLI (JSON in / JSON out)

```python
# api/tasks/cli.py
import json
import sys
from api.services.order_service import OrderService

def main():
    payload = json.loads(sys.stdin.read() or "{}")
    result = OrderService().create_order(payload)
    output = {"status": result.status_code, "body": result.json()}
    print(json.dumps(output))

if __name__ == "__main__":
    main()
```

### BDD feature & steps

```gherkin
Feature: Order API
  Scenario: Create order successfully
    Given I have a valid order payload
    When I submit the order
    Then the order should be created
```

```python
# api/features/steps/order_api_steps.py
from pytest_bdd import given, when, then
from api.services.order_service import OrderService
from core.logging import get_logger
from core.reporting.step_decorators import bdd_step

logger = get_logger(__name__)

@given("I have a valid order payload")
@bdd_step("Given I have a valid order payload")
def payload(order_payload):
    logger.info("Preparing order payload")
    return order_payload

@when("I submit the order")
@bdd_step("When I submit the order")
def submit(order_payload, context):
    logger.info("Submitting order payload")
    context.response = OrderService().create_order(order_payload)

@then("the order should be created")
@bdd_step("Then the order should be created")
def verify(context):
    logger.info("Asserting order created, status: %s", context.response.status_code)
    assert context.response.status_code == 201
```

### Step logging requirement

- **Every BDD step MUST log** its intent and key values (e.g., URL, payload summary, status code) using the shared logger from `core.logging`.

## Allure reporting

```bash
pytest -m api --alluredir=artifacts/allure
allure generate artifacts/allure -o reports/allure --clean
```

- Define a shared decorator in `core` (wrapping `allure.step`) and reference it from the BDD feature & steps layer (`features/steps`) for traceability.
- Attach request/response payloads on failure in a pytest hook under `core/reporting`.

## CI checklist

- Run API and UI suites separately: `pytest -m api` and `pytest -m ui`.
- Publish Allure results as CI artifacts.
- Reuse the same `core/` utilities for data, config, and reporting.
