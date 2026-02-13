from playwright.sync_api import Page

from core.logging import get_logger

logger = get_logger(__name__)

def fill(page: Page, locator: str, value: str) -> None:
    logger.info("Filling locator: %s", locator)
    page.locator(locator).fill(value)
