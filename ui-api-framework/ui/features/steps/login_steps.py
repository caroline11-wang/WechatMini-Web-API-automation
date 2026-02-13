from pytest_bdd import given, when, then

from core.config import settings
from ui.services import LoginAndPlaceOrder


@given("I authenticate as a valid buyer")
def authenticate(page):
    flow = LoginAndPlaceOrder(page)
    flow.login_page.login(settings.username, settings.password)


@when("I place a standard order")
def place_order(page):
    flow = LoginAndPlaceOrder(page)
    flow.place_order_page.place_order()


@then("I should see the confirmation receipt")
def verify(page):
    flow = LoginAndPlaceOrder(page)
    flow.place_order_page.expect_receipt()
