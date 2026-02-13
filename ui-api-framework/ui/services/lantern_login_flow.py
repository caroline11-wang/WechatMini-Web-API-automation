from playwright.sync_api import Page

from core.logging import get_logger
from ui.pageobjects import LanternLoginPage, LanternSpaceSelectionPage

logger = get_logger(__name__)


class LanternLoginFlow:
    def __init__(self, page: Page):
        self.page = page
        self.login_page = LanternLoginPage(page)
        self.space_selection_page = LanternSpaceSelectionPage(page)

    def login_and_enter_space(self, login_url: str, space_name: str = "总部运营") -> None:
        logger.info("Opening Lantern login page: %s", login_url)
        self.login_page.open(login_url)
        self.login_page.assert_loaded()

        logger.info("Starting login flow")
        self.login_page.start_login()
        self.login_page.wait_for_qr_login()

        logger.info("Selecting space: %s", space_name)
        self.space_selection_page.assert_loaded()
        self.space_selection_page.enter_space(space_name)

        if space_name in {"总部运营", "HQ"}:
            self.page.wait_for_url("**/HQ/**", timeout=60000)
