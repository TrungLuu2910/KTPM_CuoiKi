"""R02 - Danh sach & Sap xep"""
import re

import pytest
from playwright.sync_api import expect


def test_R02_1_hien_thi_6_san_pham(inventory):
    expect(inventory.items).to_have_count(6)
    expect(inventory.descriptions).to_have_count(6)
    expect(inventory.add_buttons).to_have_count(6)
    for name in inventory.name_list():
        assert name.strip()
    for price in inventory.prices.all_inner_texts():
        assert re.fullmatch(r"\$\d+\.\d{2}", price), price
    srcs = [img.get_attribute("src") for img in inventory.images.all()]
    assert len(srcs) == 6 and len(set(srcs)) == 6, "moi san pham phai co anh rieng"


@pytest.mark.xfail(reason="problem_user hien thi cung mot anh cho moi san pham (loi co chu dich)")
def test_R02_1_problem_user_anh_rieng_biet(login_as):
    inv = login_as("problem_user")
    expect(inv.items).to_have_count(6)
    srcs = [img.get_attribute("src") for img in inv.images.all()]
    assert len(set(srcs)) == 6


def test_R02_2_sap_xep_theo_ten(inventory):
    inventory.sort("az")
    names = inventory.name_list()
    assert names == sorted(names)
    inventory.sort("za")
    names = inventory.name_list()
    assert names == sorted(names, reverse=True)


def test_R02_3_sap_xep_theo_gia(inventory):
    inventory.sort("lohi")
    prices = inventory.price_list()
    assert prices == sorted(prices)
    inventory.sort("hilo")
    prices = inventory.price_list()
    assert prices == sorted(prices, reverse=True)


def test_R02_4_xem_chi_tiet(inventory, page):
    name = inventory.names.first.inner_text()
    price = inventory.prices.first.inner_text()
    inventory.names.first.click()
    expect(page).to_have_url(re.compile(r"inventory-item\.html\?id="))
    expect(page.get_by_test_id("back-to-products")).to_be_visible()
    expect(page.get_by_test_id("inventory-item-name")).to_have_text(name)
    expect(page.get_by_test_id("inventory-item-price")).to_have_text(price)
    page.get_by_test_id("add-to-cart").click()
    expect(page.get_by_test_id("remove")).to_be_visible()
    page.get_by_test_id("back-to-products").click()
    expect(inventory.badge).to_have_text("1")
    expect(page.get_by_test_id("remove-sauce-labs-backpack")).to_be_visible()
