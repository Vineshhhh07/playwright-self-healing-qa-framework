from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    def load(self):
        self.open(self.URL)
        return self

    def login(self, username: str, password: str, submit_key: str = "login.submit"):
        self.fill("login.username", username)
        self.fill("login.password", password)
        self.click(submit_key)

    def error_message(self) -> str:
        return self.text("login.error")
