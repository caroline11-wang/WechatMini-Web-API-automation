from typing import Optional

from playwright.sync_api import Page

from ui.actionlayer import buttons, inputs, waits
from ui.pageobjects.header_user_menu import HeaderUserMenu


class HqUserManagementPage:
    def __init__(self, page: Page):
        self.page = page
        self.header = HeaderUserMenu(page)
        self._title = "text=用户管理"
        self._breadcrumb = "main nav >> text=权限管理"
        self._new_user_btn = "button:has-text('新建用户')"
        self._search_input = "input[placeholder='请输入企微ID']"
        self._reset_btn = "button:has-text('重置')"
        self._search_btn = "button:has-text('搜索')"
        self._table = "table"
        self._row_action = "button:has-text('{action}')"
        self._pagination_next = "text=下一页"
        self._pagination_prev = "text=上一页"

    def assert_loaded(self) -> None:
        waits.wait_for_visible(self.page, self._title)
        waits.wait_for_visible(self.page, self._breadcrumb)

    def search_user(self, keyword: str) -> None:
        inputs.fill(self.page, self._search_input, keyword)
        buttons.click(self.page, self._search_btn)

    def reset_filters(self) -> None:
        buttons.click(self.page, self._reset_btn)

    def open_new_user(self) -> None:
        buttons.click(self.page, self._new_user_btn)

    def click_row_action(self, action_name: str, row_keyword: Optional[str] = None) -> None:
        if row_keyword:
            row = self.page.locator(f"tr:has-text('{row_keyword}')").first
            row.locator(self._row_action.format(action=action_name)).click()
            return
        buttons.click(self.page, self._row_action.format(action=action_name))

    def next_page(self) -> None:
        buttons.click(self.page, self._pagination_next)

    def prev_page(self) -> None:
        buttons.click(self.page, self._pagination_prev)

    def go_to_page(self, page_number: int) -> None:
        buttons.click(self.page, f"text={page_number}")
