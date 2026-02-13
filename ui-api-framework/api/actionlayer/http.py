from __future__ import annotations

from typing import Optional

import requests

from core.logging import get_logger

logger = get_logger(__name__)


class HttpClient:
    def __init__(self, base_url: str, headers: Optional[dict] = None, timeout: int = 30):
        self.base_url = base_url.rstrip("/")
        self.headers = headers or {}
        self.timeout = timeout

    def get(self, path: str, **kwargs):
        url = f"{self.base_url}/{path.lstrip('/')}"
        logger.info("GET %s", url)
        return requests.get(url, headers=self.headers, timeout=self.timeout, **kwargs)

    def post(self, path: str, json=None, **kwargs):
        url = f"{self.base_url}/{path.lstrip('/')}"
        logger.info("POST %s", url)
        return requests.post(url, headers=self.headers, json=json, timeout=self.timeout, **kwargs)

    def put(self, path: str, json=None, **kwargs):
        url = f"{self.base_url}/{path.lstrip('/')}"
        logger.info("PUT %s", url)
        return requests.put(url, headers=self.headers, json=json, timeout=self.timeout, **kwargs)

    def delete(self, path: str, **kwargs):
        url = f"{self.base_url}/{path.lstrip('/')}"
        logger.info("DELETE %s", url)
        return requests.delete(url, headers=self.headers, timeout=self.timeout, **kwargs)

    def patch(self, path: str, json=None, **kwargs):
        url = f"{self.base_url}/{path.lstrip('/')}"
        logger.info("PATCH %s", url)
        return requests.patch(url, headers=self.headers, json=json, timeout=self.timeout, **kwargs)
