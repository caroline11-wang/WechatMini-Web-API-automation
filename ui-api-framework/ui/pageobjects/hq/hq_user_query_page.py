from playwright.sync_api import Page

from ui.actionlayer import buttons, inputs, selects, waits
from ui.pageobjects.header_user_menu import HeaderUserMenu


class HqUserQueryPage:
    def __init__(self, page: Page):
        self.page = page
        self.header = HeaderUserMenu(page)
        self._title = "text=用户信息查询"
        self._breadcrumb = "main nav >> text=权限管理"
        self._dealer_combo = "xpath=//span[normalize-space()='请选择经销商']/ancestor::div[contains(@class,'ant-select-selector')][1]"
        self._dealer_option = "text={name}"
        self._wecom_input = "input[placeholder='请输入企微账号']"
        self._query_btn = "button:has-text('查询')"

    def assert_loaded(self) -> None:
        waits.wait_for_visible(self.page, self._title)
        waits.wait_for_visible(self.page, self._breadcrumb)

    def select_dealer(self, name: str) -> None:
        selects.select_from_dropdown(self.page, self._dealer_combo, name)

    def enter_wecom_account(self, account: str) -> None:
        inputs.fill(self.page, self._wecom_input, account)

    def submit_query(self) -> None:
        buttons.click(self.page, self._query_btn)
