from typing import Optional

from playwright.sync_api import Page

from core.logging import get_logger
from ui.pageobjects import HqUserManagementPage

logger = get_logger(__name__)


class HqUserManagementFlow:
    def __init__(self, page: Page):
        self.page = page
        self.user_management_page = HqUserManagementPage(page)

    def assert_on_page(self) -> None:
        self.user_management_page.assert_loaded()

    def search_user(self, keyword: str) -> None:
        logger.info("Searching user with keyword: %s", keyword)
        self.user_management_page.search_user(keyword)

    def reset_filters(self) -> None:
        logger.info("Resetting user filters")
        self.user_management_page.reset_filters()

    def open_new_user(self) -> None:
        logger.info("Opening new user dialog")
        self.user_management_page.open_new_user()

    def click_action(self, action_name: str, row_keyword: Optional[str] = None) -> None:
        logger.info("Clicking action '%s' for row '%s'", action_name, row_keyword)
        self.user_management_page.click_row_action(action_name, row_keyword)
