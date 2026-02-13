from api.actionlayer import HttpClient
from core.config import settings


class OrderService:
    def __init__(self):
        self.client = HttpClient(settings.api_base_url, headers=settings.auth_headers())

    def create_order(self, payload: dict):
        return self.client.post("/orders", json=payload)
