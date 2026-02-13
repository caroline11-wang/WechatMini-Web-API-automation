import time

from pytest_bdd import given, when, then, parsers

from core.logging import get_logger
from core.reporting.step_decorators import bdd_step
from ui.services import HqUserQueryFlow

logger = get_logger(__name__)


@given("I am on the HQ user query page")
@then("I am on the HQ user query page")
@bdd_step("And I am on the HQ user query page")
def on_hq_user_query_page(page):
    logger.info("Opening HQ user query page")
    flow = HqUserQueryFlow(page)
    flow.open_user_query()
    flow.assert_on_page()


@when(parsers.parse('I query user for dealer "{dealer}" and account "{account}"'))
@bdd_step("When I query user for dealer \"{dealer}\" and account \"{account}\"")
def query_user(page, dealer, account):
    logger.info("Querying user for dealer: %s, account: %s", dealer, account)
    HqUserQueryFlow(page).query_user(dealer, account)
    time.sleep(3)


@then("the HQ user query page should be visible")
@bdd_step("Then the HQ user query page should be visible")
def verify_hq_user_query_page(page):
    logger.info("Verifying HQ user query page is visible")
    HqUserQueryFlow(page).assert_on_page()
    time.sleep(3)
