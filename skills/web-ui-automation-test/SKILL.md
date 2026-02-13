---
name: web-ui-automation-test
description: Builds a Python Playwright UI automation stack using layered Page Object Model, pytest-bdd (Cucumber syntax), and Allure reporting, designed to share a common core with API automation.
allowed-tools: Bash(python:*|pip:*|playwright:*|pytest:*|allure:*)
---

# Playwright UI Automation (Python + POM + BDD + Allure)

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install playwright pytest pytest-bdd allure-pytest python-dotenv
playwright install chromium
pytest -m smoke --alluredir=artifacts/allure
allure serve artifacts/allure
```

## Layered architecture

1. **Action layer (low-level interactions)**
   - Wrap `page` primitives (click, fill, select, wait, assertions) into reusable helpers per widget type.
   - Centralize logging, retries, tracing, screenshots.
2. **Page Object Model layer**
   - Encapsulates locators and workflows per page or component.
   - Delegates to action layer; exposes intent-style methods like `login_page.login(user, pwd)`.
3. **Service/Glue layer**
   - Implements business flows that span multiple pages (e.g., `LoginAndCheckoutFlow`).
   - Loads test data/config (env vars, YAML, fixtures) and orchestrates POM methods.
4. **BDD feature layer**
   - `*.feature` files capture Given/When/Then scenarios.
   - Step definitions bind Gherkin to service/page methods via `pytest-bdd` hooks.

## Reference structure (shared with API framework)

```text
project/
├── core/
│   ├── config/
│   ├── data/
│   ├── logging/
│   ├── assertions/
│   └── reporting/
├── ui/
│   ├── actionlayer/
│   │   ├── __init__.py
│   │   ├── buttons.py
│   │   ├── inputs.py
│   │   └── waits.py
│   ├── pageobjects/
│   │   ├── __init__.py
│   │   ├── login_page.py
│   │   └── place_order_page.py
│   ├── services/
│   │   └── login_and_place_order.py
│   ├── features/
│   │   ├── login.feature
│   │   └── steps/
│   │       └── login_steps.py
│   └── tests/
│       └── conftest.py
├── api/
│   └── ... (API layers live here)
└── pyproject.toml / requirements.txt
```

## Sample snippets

### Action layer button helper

```python
# actionlayer/buttons.py
from playwright.sync_api import Page

def click(page: Page, locator: str) -> None:
    page.locator(locator).click()
```

### Page Object

```python
# pageobjects/login_page.py
from actionlayer import buttons, inputs

class LoginPage:
    def __init__(self, page):
        self.page = page
        self._username = "#username"
        self._password = "#password"
        self._submit = "button[type=submit]"

    def login(self, username: str, password: str) -> None:
        self.fill_username(username)
        self.fill_password(password)
        self.click_submit()

    def fill_username(self, username: str) -> None:
        inputs.fill(self.page, self._username, username)

    def fill_password(self, password: str) -> None:
        inputs.fill(self.page, self._password, password)

    def click_submit(self) -> None:
        buttons.click(self.page, self._submit)
```

### Service

```python
# services/login_and_place_order.py
from pageobjects.login_page import LoginPage
from pageobjects.place_order_page import PlaceOrderPage
from utils.config import creds

class LoginAndPlaceOrder:
    def __init__(self, page):
        self.page = page
        self.login_page = LoginPage(page)
        self.place_order_page = PlaceOrderPage(page)

    def execute(self) -> None:
        self.login_page.login(creds.username, creds.password)
        self.place_order_page.place_order()
```

### BDD feature & steps

```gherkin
Feature: Login and place order
  Scenario: Happy path checkout
    Given I authenticate as a valid buyer
    When I place a standard order
    Then I should see the confirmation receipt
```

```python
# features/steps/login_steps.py
from pytest_bdd import given, when, then
from services.login_and_place_order import LoginAndPlaceOrder
from core.logging import get_logger
from ui.features.steps.step_decorators import bdd_step

logger = get_logger(__name__)

@given("I authenticate as a valid buyer")
@bdd_step("Given I authenticate as a valid buyer")
def authenticate(flow: LoginAndPlaceOrder):
    logger.info("Authenticating buyer")
    flow.login_page.login()

@when("I place a standard order")
@bdd_step("When I place a standard order")
def place_order(flow: LoginAndPlaceOrder):
    logger.info("Placing standard order")
    flow.place_order_page.place_order()

@then("I should see the confirmation receipt")
@bdd_step("Then I should see the confirmation receipt")
def verify(flow: LoginAndPlaceOrder):
    logger.info("Verifying confirmation receipt")
    flow.place_order_page.expect_receipt()
```

### Step logging requirement

- **Every BDD step MUST log** its intent and key values using the shared logger from `core.logging`.

## Pytest glue & fixtures

- Use `tests/conftest.py` to instantiate the Playwright browser, provide `page` fixtures, and yield `LoginAndPlaceOrder` flow objects to step files.
- Tag scenarios with markers (`@smoke`, `@regression`) and map to `pytest -m` filters.
- Enable parallelism via `pytest -n auto` (needs `pytest-xdist`).

## Configuration & secrets

- Store URLs, credentials, toggles in `.env`, YAML, or JSON; load through a `utils/config.py` that reads environment-specific files.
- Never hardcode secrets; rely on CI secret stores or runtime injection.

## Allure reporting

```bash
pytest --alluredir=artifacts/allure
allure serve artifacts/allure            # ad-hoc HTML
allure generate artifacts/allure -o reports/allure --clean
```

- Define a shared decorator in `core` (wrapping `allure.step`) and reference it from the BDD feature & steps layer （`features/steps/`） for traceability.
- Capture screenshots via `pytest` fixtures on failure and attach with `allure.attach.file`.
- Publish reports as CI artifacts or static site.



## CI integration checklist

- Lint/type check: `ruff`, `mypy`.
- Run `playwright install --with-deps` in CI image.
- Cache `.venv` or pip downloads for speed.
- Upload Allure results, then host via `allurectl` or containerized Allure server.
