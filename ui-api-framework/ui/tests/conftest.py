from __future__ import annotations

from pathlib import Path

import pytest

pytest_plugins = [
    "ui.features.steps.lantern_hq_steps",
    "ui.features.steps.hq_user_query_steps",
]
from playwright.sync_api import Browser, Page, sync_playwright

from core.config import settings
from core.reporting import attach_screenshot
import allure
from pytest_bdd import given, when, then, parsers


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.fixture(scope="session")
def browser() -> Browser:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=settings.headless)
        yield browser
        browser.close()


@pytest.fixture()
def page(browser: Browser) -> Page:
    context = browser.new_context(base_url=settings.base_url)
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture(autouse=True)
def _capture_screenshot_on_failure(request, page: Page):
    yield
    rep = getattr(request.node, "rep_call", None)
    if rep and rep.failed:
        screenshots_dir = Path("artifacts/screenshots")
        screenshots_dir.mkdir(parents=True, exist_ok=True)
        safe_name = request.node.nodeid.replace("/", "_").replace(":", "_")
        path = screenshots_dir / f"{safe_name}.png"
        page.screenshot(path=str(path), full_page=True)
        attach_screenshot(path)


def pytest_bdd_before_scenario(request, feature, scenario):
    """Customize Allure test names to show Feature/Scenario titles."""
    allure.dynamic.feature(feature.name)
    allure.dynamic.title(scenario.name)
