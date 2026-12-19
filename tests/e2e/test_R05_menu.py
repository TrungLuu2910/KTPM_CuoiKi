"""R05 - Menu & Tien ich"""
from playwright.sync_api import expect

from pages.inventory_page import BACKPACK, BIKE_LIGHT


def test_R05_1_reset_app_state(inventory):
    inventory.add(BACKPACK)
    inventory.add(BIKE_LIGHT)
    expect(inventory.badge).to_have_text("2")
    inventory.reset_app_state()
    expect(inventory.badge).to_have_count(0)
