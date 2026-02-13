import time

from pytest_bdd import given, when, then

from core.logging import get_logger
from core.reporting.step_decorators import bdd_step
from ui.services import LanternLoginFlow

logger = get_logger(__name__)


@given("I have the Lantern login URL", target_fixture="lantern_login_url")
@bdd_step("Given I have the Lantern login URL")
def lantern_login_url():
    url = "https://lantern.ppd.nexttao.com/retail-mgmt-ui/login"
    logger.info("Using Lantern login URL: %s", url)
    return url


@when("I login via QR and enter the HQ space")
@bdd_step("When I login via QR and enter the HQ space")
def login_and_enter_hq(page, lantern_login_url):
    logger.info("Wait for user manual logging in and entering HQ space")
    time.sleep(5)
    LanternLoginFlow(page).login_and_enter_space(lantern_login_url, "总部运营")


@then("I should land in the HQ space")
@bdd_step("Then I should land in the HQ space")
def verify_hq_space(page):
    logger.info("Verifying HQ space in URL")
    assert "/HQ/" in page.url
