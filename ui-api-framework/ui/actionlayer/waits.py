from playwright.sync_api import Page

from core.logging import get_logger

logger = get_logger(__name__)

def wait_for_visible(page: Page, locator: str, timeout: int = 5000) -> None:
    logger.info("Waiting for locator to be visible: %s", locator)
    page.locator(locator).wait_for(state="visible", timeout=timeout)
