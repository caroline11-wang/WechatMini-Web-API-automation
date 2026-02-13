from pytest_bdd import given, when, then

from api.services import OrderService
from core.logging import get_logger
from core.reporting.step_decorators import bdd_step

logger = get_logger(__name__)


@given("I have a valid order payload")
@bdd_step("Given I have a valid order payload")
def payload(order_payload):
    logger.info("Preparing order payload")
    return order_payload


@when("I submit the order")
@bdd_step("When I submit the order")
def submit(order_payload, context):
    logger.info("Submitting order payload")
    context.response = OrderService().create_order(order_payload)


@then("the order should be created")
@bdd_step("Then the order should be created")
def verify(context):
    logger.info("Asserting order created, status: %s", context.response.status_code)
    assert context.response.status_code == 201
