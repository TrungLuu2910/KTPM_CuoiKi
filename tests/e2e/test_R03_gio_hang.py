"""R03 - Gio hang"""
import re

import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.inventory_page import BACKPACK, BIKE_LIGHT, ONESIE

tc = pytest.mark.tc


@tc("TC_GH_01")
def test_R03_1_gio_rong_khong_co_badge(inventory):
    expect(inventory.badge).to_have_count(0)


@pytest.mark.smoke
@tc("TC_GH_02")
def test_R03_1_them_1_san_pham(inventory, page):
    inventory.add(BACKPACK)
    expect(page.get_by_test_id(f"remove-{BACKPACK}")).to_be_visible()
    expect(inventory.badge).to_have_text("1")


@tc("TC_GH_03")
def test_R03_1_them_2_san_pham(inventory):
    inventory.add(BACKPACK)
    inventory.add(BIKE_LIGHT)
    expect(inventory.badge).to_have_text("2")


@tc("TC_GH_04")
def test_R03_1_them_5_san_pham(inventory):
    inventory.add_all(except_slug=ONESIE)
    expect(inventory.badge).to_have_text("5")
    expect(inventory.add_buttons).to_have_count(1)


@tc("TC_GH_05")
def test_R03_1_them_du_6_san_pham(inventory):
    inventory.add_all()
    expect(inventory.badge).to_have_text("6")
    expect(inventory.add_buttons).to_have_count(0)


@tc("TC_GH_06")
def test_R03_1_them_tu_trang_chi_tiet(inventory, page):
    inventory.open_detail("Fleece Jacket")
    page.get_by_test_id("add-to-cart").click()
    expect(page.get_by_test_id("remove")).to_be_visible()
    expect(inventory.badge).to_have_text("1")


@tc("TC_GH_07")
def test_R03_2_xoa_o_trang_danh_sach(inventory):
    inventory.add(BACKPACK)
    inventory.add(BIKE_LIGHT)
    inventory.remove(BACKPACK)
    expect(inventory.badge).to_have_text("1")
    inventory.remove(BIKE_LIGHT)
    expect(inventory.badge).to_have_count(0)


@tc("TC_GH_08")
def test_R03_2_xoa_o_trang_chi_tiet(inventory, page):
    inventory.add(BACKPACK)
    inventory.names.first.click()
    page.get_by_test_id("remove").click()
    expect(inventory.badge).to_have_count(0)
    expect(page.get_by_test_id("add-to-cart")).to_be_visible()


@tc("TC_GH_09")
def test_R03_2_xoa_san_pham_cuoi_o_trang_gio(inventory, page):
    inventory.add(BIKE_LIGHT)
    inventory.open_cart()
    cart = CartPage(page)
    cart.remove(BIKE_LIGHT)
    expect(cart.items).to_have_count(0)
    expect(cart.badge).to_have_count(0)


@tc("TC_GH_10")
def test_R03_2_xoa_dung_san_pham_da_chon(inventory, page):
    for slug in (BACKPACK, BIKE_LIGHT, ONESIE):
        inventory.add(slug)
    inventory.open_cart()
    cart = CartPage(page)
    cart.remove(BIKE_LIGHT)
    expect(cart.names).to_have_text(["Sauce Labs Backpack", "Sauce Labs Onesie"])
    expect(cart.badge).to_have_text("2")


@tc("TC_GH_11")
def test_R03_2_them_xoa_them_lai_lien_tiep(inventory, page):
    for _ in range(3):
        inventory.add(BACKPACK)
        inventory.remove(BACKPACK)
    inventory.add(BACKPACK)
    expect(inventory.badge).to_have_text("1")
    inventory.open_cart()
    cart = CartPage(page)
    expect(cart.items).to_have_count(1)
    expect(cart.quantities).to_have_text(["1"])


@tc("TC_GH_12")
def test_R03_3_du_lieu_trang_gio_hang(inventory, page):
    inventory.add(BACKPACK)
    inventory.add(BIKE_LIGHT)
    inventory.open_cart()
    cart = CartPage(page)
    expect(cart.items).to_have_count(2)
    expect(cart.names).to_have_text(["Sauce Labs Backpack", "Sauce Labs Bike Light"])
    expect(cart.prices).to_have_text(["$29.99", "$9.99"])
    expect(cart.quantities).to_have_text(["1", "1"])
    for desc in cart.descriptions.all_inner_texts():
        assert desc.strip()


@tc("TC_GH_13")
def test_R03_3_mo_gio_hang_rong(inventory, page):
    inventory.open_cart()
    cart = CartPage(page)
    expect(cart.items).to_have_count(0)
    expect(cart.badge).to_have_count(0)
    expect(cart.continue_shopping_button).to_be_visible()


@tc("TC_GH_14")
def test_R03_3_continue_shopping(inventory, page):
    inventory.add(BACKPACK)
    inventory.open_cart()
    CartPage(page).continue_shopping()
    expect(page).to_have_url(re.compile(r"/inventory\.html"))
    expect(inventory.badge).to_have_text("1")


@tc("TC_GH_15")
def test_R03_3_mo_chi_tiet_tu_gio_hang(inventory, page):
    inventory.add(BACKPACK)
    inventory.open_cart()
    CartPage(page).names.first.click()
    expect(page.get_by_test_id("inventory-item-name")).to_have_text("Sauce Labs Backpack")
    expect(page.get_by_test_id("remove")).to_be_visible()


@tc("TC_GH_16")
def test_R03_3_tai_lai_trang_khong_mat_gio(inventory, page):
    inventory.add(BACKPACK)
    inventory.add(BIKE_LIGHT)
    inventory.open_cart()
    page.reload()
    cart = CartPage(page)
    expect(cart.items).to_have_count(2)
    expect(cart.badge).to_have_text("2")
