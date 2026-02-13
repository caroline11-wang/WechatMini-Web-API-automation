from api.actionlayer import HttpClient
from core.config import settings


class LoginStatusService:
    def __init__(self):
        self.client = HttpClient(settings.api_base_url, headers=settings.auth_headers())

    def fetch_login_page(self, path: str):
        return self.client.get(path)
