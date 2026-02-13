from playwright.sync_api import Page

from core.logging import get_logger

logger = get_logger(__name__)

def click(page: Page, locator: str) -> None:
    logger.info("Clicking locator: %s", locator)
    page.locator(locator).click()
