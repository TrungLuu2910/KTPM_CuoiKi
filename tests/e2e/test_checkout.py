import pytest
from playwright.sync_api import expect

from pages.checkout_page import CheckoutPage


def go_to_checkout(inventory):
    inventory.add("sauce-labs-backpack")
    inventory.open_cart()
    checkout = CheckoutPage(inventory.page)
    checkout.start()
    return checkout


@pytest.mark.smoke
def test_checkout_success(inventory):
    checkout = go_to_checkout(inventory)
    checkout.fill_info("An", "Nguyen", "700000")
    expect(checkout.subtotal).to_contain_text("29.99")
    checkout.finish()
    expect(checkout.complete).to_have_text("Thank you for your order!")


@pytest.mark.parametrize(
    "first, last, postal, message",
    [
        ("", "Nguyen", "700000", "First Name is required"),
        ("An", "", "700000", "Last Name is required"),
        ("An", "Nguyen", "", "Postal Code is required"),
    ],
    ids=["thieu-ten", "thieu-ho", "thieu-ma-buu-chinh"],
)
def test_checkout_missing_info(inventory, first, last, postal, message):
    checkout = go_to_checkout(inventory)
    checkout.fill_info(first, last, postal)
    expect(checkout.error).to_contain_text(message)
