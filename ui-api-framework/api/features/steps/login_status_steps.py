from pytest_bdd import given, when, then

from api.services import LoginStatusService
from core.logging import get_logger
from core.reporting.step_decorators import bdd_step

logger = get_logger(__name__)


@given("I have a login URL", target_fixture="login_url")
@bdd_step("Given I have a login URL")
def login_url():
    url = "/retail-mgmt-ui/HQ/login"
    logger.info("Using login URL path: %s", url)
    return url


@when("I request the login URL")
@bdd_step("When I request the login URL")
def request_login_url(login_url, context):
    logger.info("Requesting login URL: %s", login_url)
    context.response = LoginStatusService().fetch_login_page(login_url)


@then("the response status should be 200")
@bdd_step("Then the response status should be 200")
def verify_status(context):
    logger.info("Asserting response status equals 200, actual: %s", context.response.status_code)
    assert context.response.status_code == 200
