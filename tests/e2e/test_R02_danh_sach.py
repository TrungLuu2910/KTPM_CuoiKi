"""R02 - Danh sach & Sap xep"""
import re

import pytest
from playwright.sync_api import expect

from pages.inventory_page import BACKPACK

BASE = "https://www.saucedemo.com/"
tc = pytest.mark.tc
PRICES = {
    "Sauce Labs Backpack": 29.99,
    "Sauce Labs Bike Light": 9.99,
    "Sauce Labs Bolt T-Shirt": 15.99,
    "Sauce Labs Fleece Jacket": 49.99,
    "Sauce Labs Onesie": 7.99,
    "Test.allTheThings() T-Shirt (Red)": 15.99,
}


@tc("TC_SP_01")
def test_R02_1_so_luong_va_thanh_phan(inventory):
    expect(inventory.items).to_have_count(6)
    expect(inventory.descriptions).to_have_count(6)
    expect(inventory.add_buttons).to_have_count(6)
    expect(inventory.images).to_have_count(6)
    for name in inventory.name_list():
        assert name.strip()
    for price in inventory.prices.all_inner_texts():
        assert re.fullmatch(r"\$\d+\.\d{2}", price), price


@tc("TC_SP_02")
def test_R02_1_anh_rieng_biet(inventory):
    srcs = [img.get_attribute("src") for img in inventory.images.all()]
    assert len(set(srcs)) == 6, "moi san pham phai co anh rieng"


@tc("TC_SP_02")
@pytest.mark.xfail(reason="problem_user hien thi cung mot anh cho moi san pham (loi co chu dich)")
def test_R02_1_problem_user_anh_rieng_biet(login_as):
    inv = login_as("problem_user")
    expect(inv.items).to_have_count(6)
    srcs = [img.get_attribute("src") for img in inv.images.all()]
    assert len(set(srcs)) == 6


@tc("TC_SP_03")
def test_R02_1_don_gia_dung(inventory):
    actual = dict(zip(inventory.name_list(), inventory.price_list()))
    assert actual == PRICES


@tc("TC_SP_04")
def test_R02_2_sap_xep_ten_a_den_z(inventory):
    inventory.sort("az")
    names = inventory.name_list()
    assert names == sorted(names)


@tc("TC_SP_05")
def test_R02_2_sap_xep_ten_z_den_a(inventory):
    inventory.sort("za")
    names = inventory.name_list()
    assert names == sorted(names, reverse=True)


@tc("TC_SP_06")
def test_R02_3_sap_xep_gia_tang(inventory):
    inventory.sort("lohi")
    prices = inventory.price_list()
    assert prices == sorted(prices)


@tc("TC_SP_07")
def test_R02_3_sap_xep_gia_giam(inventory):
    inventory.sort("hilo")
    prices = inventory.price_list()
    assert prices == sorted(prices, reverse=True)


@tc("TC_SP_08")
def test_R02_3_doi_sap_xep_sau_khi_them_gio(inventory, page):
    inventory.add(BACKPACK)
    inventory.sort("hilo")
    expect(page.get_by_test_id(f"remove-{BACKPACK}")).to_be_visible()
    expect(inventory.badge).to_have_text("1")
    prices = inventory.price_list()
    assert prices == sorted(prices, reverse=True)


@tc("TC_SP_09")
def test_R02_4_mo_chi_tiet_bang_anh_kiem_tra_url(inventory, page):
    page.get_by_alt_text("Sauce Labs Bike Light").click()
    expect(page).to_have_url(re.compile(r"inventory-item\.html\?id=0"))
    expect(page.get_by_test_id("back-to-products")).to_be_visible()
    expect(page.locator(".inventory_details_name")).to_have_text("Sauce Labs Bike Light")
    expect(page.get_by_test_id("inventory-item-price")).to_have_text("$9.99")


@tc("TC_SP_10")
def test_R02_4_mo_chi_tiet_bang_anh_kiem_tra_thong_tin(inventory, page):
    page.get_by_alt_text("Sauce Labs Bike Light").click()
    expect(page.locator(".inventory_details_name")).to_have_text("Sauce Labs Bike Light")
    expect(page.get_by_test_id("inventory-item-price")).to_have_text("$9.99")


@tc("TC_SP_11")
def test_R02_4_quay_lai_danh_sach(inventory, page):
    inventory.names.first.click()
    page.get_by_test_id("back-to-products").click()
    expect(page).to_have_url(re.compile(r"/inventory\.html"))
    expect(inventory.items).to_have_count(6)


@tc("TC_SP_12")
def test_R02_4_dong_bo_nut_add_remove(inventory, page):
    inventory.open_detail("Sauce Labs Onesie")
    page.get_by_test_id("add-to-cart").click()
    expect(page.get_by_test_id("remove")).to_be_visible()
    page.get_by_test_id("back-to-products").click()
    expect(page.get_by_test_id("remove-sauce-labs-onesie")).to_be_visible()
    expect(inventory.badge).to_have_text("1")


@tc("TC_SP_13")
@pytest.mark.parametrize(
    "item_id, name",
    [(0, "Sauce Labs Bike Light"), (5, "Sauce Labs Fleece Jacket")],
)
def test_R02_4_id_o_hai_bien_hop_le(inventory, page, item_id, name):
    page.goto(f"{BASE}inventory-item.html?id={item_id}")
    expect(page.get_by_test_id("inventory-item-name")).to_have_text(name)


@pytest.mark.xfail(
    reason="Swag Labs van hien nut add-to-cart voi ID san pham ngoai pham vi",
    strict=False,
)
@pytest.mark.parametrize(
    "item_id",
    [pytest.param(-1, marks=tc("TC_SP_14")), pytest.param(6, marks=tc("TC_SP_15"))],
)
def test_R02_4_id_ngoai_bien(inventory, page, item_id):
    page.goto(f"{BASE}inventory-item.html?id={item_id}")
    expect(page.locator("body")).to_contain_text(
        re.compile(r"not found|can.?t find|cannot find|couldn.?t find", re.IGNORECASE)
    )
    expect(page.get_by_test_id("add-to-cart")).to_have_count(0)
    expect(page.get_by_test_id("inventory-item-name")).not_to_have_text(
        re.compile(r"Sauce Labs|Test\.allTheThings")
    )