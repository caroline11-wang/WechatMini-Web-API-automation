import pytest

from api.actionlayer import HttpClient


@pytest.mark.api
def test_login_url_returns_200():
    client = HttpClient("https://lantern.ppd.nexttao.com")
    response = client.get("/retail-mgmt-ui/HQ/login")
    assert response.status_code == 200
