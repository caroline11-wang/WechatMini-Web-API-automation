from playwright.sync_api import Page

from ui.actionlayer import navigation, waits


class LanternLoginPage:
    def __init__(self, page: Page):
        self.page = page
        self._title = "text=WeCom Omni Service"
        self._login_iframe = "iframe"
        self._qr_login_text = "text=/扫码登录|扫码/"
        self._post_login_space_title = "text=请选择您要访问的空间"

    def open(self, url: str) -> None:
        navigation.goto(self.page, url)

    def assert_loaded(self) -> None:
        waits.wait_for_visible(self.page, self._title)

    def start_login(self) -> None:
        # Login flow is QR-based; ensure iframe (if any) is present
        try:
            waits.wait_for_visible(self.page, self._login_iframe, timeout=5000)
        except Exception:
            pass

    def wait_for_qr_login(self, timeout: int = 120000) -> None:
        # Wait for QR screen if present, then for authenticated landing
        try:
            waits.wait_for_visible(self.page, self._qr_login_text, timeout=5000)
        except Exception:
            pass
        waits.wait_for_visible(self.page, self._post_login_space_title, timeout=timeout)
