from playwright.sync_api import Page

from ui.pageobjects import LoginPage, PlaceOrderPage
from core.config import settings


class LoginAndPlaceOrder:
    def __init__(self, page: Page):
        self.page = page
        self.login_page = LoginPage(page)
        self.place_order_page = PlaceOrderPage(page)

    def execute(self) -> None:
        self.login_page.login(settings.username, settings.password)
        self.place_order_page.place_order()
