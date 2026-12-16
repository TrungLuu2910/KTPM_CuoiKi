import pytest
from playwright.sync_api import expect


@pytest.mark.smoke
def test_add_and_remove(inventory):
    inventory.add("sauce-labs-backpack")
    inventory.add("sauce-labs-bike-light")
    expect(inventory.badge).to_have_text("2")
    inventory.remove("sauce-labs-backpack")
    expect(inventory.badge).to_have_text("1")


def test_sort_price_low_to_high(inventory):
    inventory.sort("lohi")
    prices = inventory.price_values()
    assert prices and prices == sorted(prices)
