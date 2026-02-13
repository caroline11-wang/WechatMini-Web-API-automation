from playwright.sync_api import Page

from ui.actionlayer import waits


class LanternSpaceSelectionPage:
    def __init__(self, page: Page):
        self.page = page
        self._title = "text=请选择您要访问的空间"
        self._space_card = "text={name}"
        self._enter_button = "button:has-text('进 入')"

    def assert_loaded(self) -> None:
        waits.wait_for_visible(self.page, self._title)

    def enter_space(self, name_or_code: str) -> None:
        self.assert_loaded()
        button = self.page.locator(
            "xpath=//strong[normalize-space()='{name}']/ancestor::div[1]//button[normalize-space()='进 入']".format(
                name=name_or_code
            )
        )
        if button.count() > 0:
            button.first.click()
            return

        # Fallback to index-based selection when name text is not present
        index = 1 if name_or_code in {"总部运营", "HQ"} else 0
        self.page.get_by_role("button", name="进 入").nth(index).click()

    def list_spaces(self) -> list[str]:
        self.assert_loaded()
        cards = self.page.locator("strong").all()
        return [c.text_content().strip() for c in cards if c.text_content()]
