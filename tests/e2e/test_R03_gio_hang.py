"""R03 - Gio hang"""
import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.inventory_page import BACKPACK, BIKE_LIGHT


@pytest.mark.smoke
def test_R03_1_them_vao_gio(inventory, page):
    inventory.add(BACKPACK)
    expect(page.get_by_test_id(f"remove-{BACKPACK}")).to_be_visible()
    expect(inventory.badge).to_have_text("1")
    inventory.add(BIKE_LIGHT)
    expect(inventory.badge).to_have_text("2")


def test_R03_2_xoa_o_trang_danh_sach(inventory):
    inventory.add(BACKPACK)
    inventory.add(BIKE_LIGHT)
    inventory.remove(BACKPACK)
    expect(inventory.badge).to_have_text("1")
    inventory.remove(BIKE_LIGHT)
    expect(inventory.badge).to_have_count(0)


def test_R03_2_xoa_o_trang_chi_tiet(inventory, page):
    inventory.add(BACKPACK)
    inventory.names.first.click()
    page.get_by_test_id("remove").click()
    expect(inventory.badge).to_have_count(0)
    expect(page.get_by_test_id("add-to-cart")).to_be_visible()


def test_R03_2_xoa_o_trang_gio_hang(inventory, page):
    inventory.add(BACKPACK)
    inventory.open_cart()
    cart = CartPage(page)
    cart.remove(BACKPACK)
    expect(cart.items).to_have_count(0)
    expect(cart.badge).to_have_count(0)


def test_R03_3_dong_bo_va_giu_du_lieu_khi_tai_lai(inventory, page):
    inventory.add(BACKPACK)
    inventory.add(BIKE_LIGHT)
    inventory.open_cart()
    cart = CartPage(page)
    expect(cart.items).to_have_count(2)
    expect(cart.names).to_have_text(["Sauce Labs Backpack", "Sauce Labs Bike Light"])
    expect(cart.quantities).to_have_text(["1", "1"])
    page.reload()
    expect(cart.items).to_have_count(2)
    expect(cart.badge).to_have_text("2")
