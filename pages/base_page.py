from utils.self_healer import SelfHealingLocator


class BasePage:
    def __init__(self, page):
        self.page = page
        self.healer = SelfHealingLocator(page)

    def open(self, url: str):
        self.page.goto(url, wait_until="domcontentloaded", timeout=30000)

    def click(self, key: str):
        self.healer.resolve(key).click()

    def fill(self, key: str, value: str):
        self.healer.resolve(key).fill(value)

    def text(self, key: str) -> str:
        return self.healer.resolve(key).inner_text().strip()
