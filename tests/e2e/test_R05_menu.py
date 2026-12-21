"""R05 - Menu & Tien ich"""
import pytest
from playwright.sync_api import expect

from pages.inventory_page import BACKPACK, BIKE_LIGHT

tc = pytest.mark.tc


@tc("TC_MN_01")
def test_R05_1_reset_khi_gio_co_san_pham(inventory):
    inventory.add(BACKPACK)
    inventory.add(BIKE_LIGHT)
    expect(inventory.badge).to_have_text("2")
    inventory.reset_app_state()
    expect(inventory.badge).to_have_count(0)


@tc("TC_MN_03")
def test_R05_1_reset_khi_gio_rong(inventory):
    inventory.reset_app_state()
    expect(inventory.badge).to_have_count(0)
    expect(inventory.title).to_be_visible()
