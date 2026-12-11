from pages.base_page import BasePage


class CheckoutPage(BasePage):
    def add_backpack_to_cart(self):
        self.click("inventory.add_backpack")

    def cart_count(self) -> str:
        return self.text("inventory.cart_badge")

    def complete_checkout(self, first_name: str, last_name: str, postal_code: str) -> str:
        self.click("inventory.cart_link")
        self.click("checkout.start_btn")
        self.fill("checkout.first_name", first_name)
        self.fill("checkout.last_name", last_name)
        self.fill("checkout.postal_code", postal_code)
        self.click("checkout.continue_btn")
        self.click("checkout.finish_btn")
        return self.text("checkout.complete_header")
