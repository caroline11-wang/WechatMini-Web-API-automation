from playwright.sync_api import Page

from ui.actionlayer import buttons, waits


class HeaderUserMenu:
    def __init__(self, page: Page):
        self.page = page
        self._menu_trigger = "text=/Welcome\\s.*/"
        self._menu_title = "text=切换空间"
        self._space_yizhile = "text=易智乐"
        self._space_hq_current = "text=总部运营"
        self._logout = "text=登出"

    def open_menu(self) -> None:
        buttons.click(self.page, self._menu_trigger)

    def assert_menu_open(self) -> None:
        waits.wait_for_visible(self.page, self._menu_title)

    def switch_space(self, name: str) -> None:
        self.open_menu()
        self.assert_menu_open()
        buttons.click(self.page, f"text={name}")

    def logout(self) -> None:
        self.open_menu()
        self.assert_menu_open()
        buttons.click(self.page, self._logout)

    def get_current_space(self) -> str:
        self.open_menu()
        self.assert_menu_open()
        current = self.page.locator("text=(当前)").first
        return (current.text_content() or "").strip()
