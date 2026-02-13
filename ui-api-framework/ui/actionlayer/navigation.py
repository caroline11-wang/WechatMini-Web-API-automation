from playwright.sync_api import Page

from core.logging import get_logger

logger = get_logger(__name__)


def goto(page: Page, url: str, wait_until: str = "domcontentloaded") -> None:
    logger.info("Navigating to URL: %s", url)
    page.goto(url, wait_until=wait_until)
