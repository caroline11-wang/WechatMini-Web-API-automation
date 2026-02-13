from urllib.parse import urlparse

from playwright.sync_api import Page

from core.logging import get_logger
from ui.actionlayer import navigation
from ui.pageobjects import HqUserQueryPage

logger = get_logger(__name__)


class HqUserQueryFlow:
    def __init__(self, page: Page):
        self.page = page
        self.user_query_page = HqUserQueryPage(page)

    def assert_on_page(self) -> None:
        self.user_query_page.assert_loaded()

    def open_user_query(self) -> None:
        parsed = urlparse(self.page.url)
        base = f"{parsed.scheme}://{parsed.netloc}"
        navigation.goto(self.page, f"{base}/retail-mgmt-ui/HQ/user-query")

    def query_user(self, dealer: str, wecom_account: str) -> None:
        logger.info("Selecting dealer: %s", dealer)
        self.user_query_page.select_dealer(dealer)
        logger.info("Entering WeCom account: %s", wecom_account)
        self.user_query_page.enter_wecom_account(wecom_account)
        logger.info("Submitting user query")
        self.user_query_page.submit_query()
