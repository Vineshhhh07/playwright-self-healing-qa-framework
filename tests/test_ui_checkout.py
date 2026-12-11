from pages.login_page import LoginPage
from pages.checkout_page import CheckoutPage
from utils.db_logger import get_healed_count


def test_e2e_login_and_checkout(browser_page):
    """Verify full E2E user journey: login -> add item -> checkout -> confirmation."""
    LoginPage(browser_page).load().login("standard_user", "secret_sauce")
    assert "inventory.html" in browser_page.url

    checkout = CheckoutPage(browser_page)
    checkout.add_backpack_to_cart()
    assert checkout.cart_count() == "1"

    confirmation = checkout.complete_checkout("Vinesh", "Tiwari", "110094")
    assert confirmation == "Thank you for your order!"


def test_locked_out_user_error_banner(browser_page):
    """Negative test verifying locked-out accounts are blocked with a clear error message."""
    login = LoginPage(browser_page).load()
    login.login("locked_out_user", "secret_sauce")
    assert "locked out" in login.error_message().lower()


def test_self_healing_recovers_from_stale_primary_selector(browser_page):
    """Demonstrates runtime self-healing when primary CSS selector breaks and SQLite audit logging."""
    before = get_healed_count("login.submit_stale_demo")

    LoginPage(browser_page).load().login(
        "standard_user",
        "secret_sauce",
        submit_key="login.submit_stale_demo",
    )
    assert "inventory.html" in browser_page.url
    assert get_healed_count("login.submit_stale_demo") == before + 1
