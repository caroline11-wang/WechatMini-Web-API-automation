import os
from dataclasses import dataclass

try:
    from dotenv import load_dotenv

    load_dotenv()
except Exception:
    pass


@dataclass(frozen=True)
class Settings:
    base_url: str = os.getenv("BASE_URL", "http://localhost:3000")
    api_base_url: str = os.getenv("API_BASE_URL", "https://lantern.ppd.nexttao.com")
    api_token: str = os.getenv("API_TOKEN", "")
    username: str = os.getenv("UI_USERNAME", "demo")
    password: str = os.getenv("UI_PASSWORD", "demo")
    headless: bool = os.getenv("HEADLESS", "false").lower() in {"1", "true", "yes"}

    def auth_headers(self) -> dict:
        if not self.api_token:
            return {}
        return {"Authorization": f"Bearer {self.api_token}"}


settings = Settings()
