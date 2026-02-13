import pytest

pytest_plugins = [
    "api.features.steps.login_status_steps",
]


@pytest.fixture()
def order_payload():
    return {"items": [{"sku": "demo", "qty": 1}]}


@pytest.fixture()
def context():
    class Context:
        response = None

    return Context()
