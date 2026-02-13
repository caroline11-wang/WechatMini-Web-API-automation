from playwright.sync_api import Page, expect

from ui.actionlayer import buttons, waits


class PlaceOrderPage:
    def __init__(self, page: Page):
        self.page = page
        self._place_order = "button[data-test=place-order]"
        self._receipt = "[data-test=receipt]"

    def place_order(self) -> None:
        buttons.click(self.page, self._place_order)

    def expect_receipt(self) -> None:
        waits.wait_for_visible(self.page, self._receipt)
        expect(self.page.locator(self._receipt)).to_be_visible()
