"""R04 - Thanh toan (Checkout)"""
import re

import pytest
from playwright.sync_api import expect

from pages.checkout_page import CheckoutPage
from pages.inventory_page import BACKPACK, BIKE_LIGHT


def go_to_step_one(inventory, *slugs):
    for slug in slugs:
        inventory.add(slug)
    inventory.open_cart()
    inventory.page.get_by_test_id("checkout").click()
    return CheckoutPage(inventory.page)


@pytest.mark.parametrize(
    "first, last, postal, message",
    [
        ("", "Nguyen", "700000", "Error: First Name is required"),
        ("An", "", "700000", "Error: Last Name is required"),
        ("An", "Nguyen", "", "Error: Postal Code is required"),
    ],
    ids=["thieu-first-name", "thieu-last-name", "thieu-postal-code"],
)
def test_R04_1_bat_buoc_nhap(inventory, page, first, last, postal, message):
    checkout = go_to_step_one(inventory, BACKPACK)
    checkout.fill_info(first, last, postal)
    expect(checkout.error).to_contain_text(message)
    expect(page).to_have_url(re.compile(r"checkout-step-one\.html"))


@pytest.mark.smoke
def test_R04_2_tinh_tien_va_thue(inventory, page):
    checkout = go_to_step_one(inventory, BACKPACK, BIKE_LIGHT)
    checkout.fill_info("An", "Nguyen", "700000")
    expect(page).to_have_url(re.compile(r"checkout-step-two\.html"))
    expect(checkout.subtotal).to_have_text("Item total: $39.98")
    expect(checkout.tax).to_have_text("Tax: $3.20")
    expect(checkout.total).to_have_text("Total: $43.18")


@pytest.mark.smoke
def test_R04_3_hoan_tat_don_hang(inventory, page):
    checkout = go_to_step_one(inventory, BACKPACK)
    checkout.fill_info("An", "Nguyen", "700000")
    checkout.finish()
    expect(page).to_have_url(re.compile(r"checkout-complete\.html"))
    expect(checkout.complete).to_have_text("Thank you for your order!")
    expect(inventory.badge).to_have_count(0)


def test_R04_4_huy_thanh_toan(inventory, page):
    checkout = go_to_step_one(inventory, BACKPACK)
    checkout.cancel()
    expect(page).to_have_url(re.compile(r"/cart\.html"))
    expect(inventory.badge).to_have_text("1")
    page.get_by_test_id("checkout").click()
    checkout.fill_info("An", "Nguyen", "700000")
    checkout.cancel()
    expect(page).to_have_url(re.compile(r"/inventory\.html"))
    expect(inventory.badge).to_have_text("1")
