from playwright.sync_api import Page

from ui.actionlayer import buttons, inputs, navigation


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self._username = "#username"
        self._password = "#password"
        self._submit = "button[type=submit]"

    def login(self, username: str, password: str) -> None:
        self.fill_username(username)
        self.fill_password(password)
        self.submit()

    def open(self, url: str) -> None:
        navigation.goto(self.page, url)

    def assert_on_page(self, url: str) -> None:
        assert self.page.url.startswith(url)

    def fill_username(self, username: str) -> None:
        inputs.fill(self.page, self._username, username)

    def fill_password(self, password: str) -> None:
        inputs.fill(self.page, self._password, password)

    def submit(self) -> None:
        buttons.click(self.page, self._submit)
