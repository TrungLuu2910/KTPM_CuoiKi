"""R06 - Yeu cau phi chuc nang.
R06.2 (trinh duyet) duoc phu boi CI chay 3 trinh duyet.
R06.3: tuong phan mau khong tu dong hoa duoc, kiem thu thu cong (ghi ro trong bao cao)."""
import re
import time

import pytest
from playwright.sync_api import expect

from pages.inventory_page import BACKPACK
from pages.login_page import LoginPage

BASE = "https://www.saucedemo.com/"


@pytest.mark.perf
def test_R06_1_hieu_nang_standard_user(page, browser_name):
    if browser_name != "chromium":
        pytest.skip("Do thoi gian chi do tren Chromium de on dinh")
    login = LoginPage(page)
    login.open()
    page.get_by_test_id("username").fill("standard_user")
    page.get_by_test_id("password").fill("secret_sauce")
    start = time.perf_counter()
    login.login_button.click()
    expect(page.get_by_test_id("title")).to_be_visible()
    assert time.perf_counter() - start <= 2.0, "tai trang chinh vuot 2 giay"
    page.get_by_test_id(f"add-to-cart-{BACKPACK}").click()
    page.get_by_test_id("shopping-cart-link").click()
    page.get_by_test_id("checkout").click()
    page.get_by_test_id("firstName").fill("An")
    page.get_by_test_id("lastName").fill("Nguyen")
    page.get_by_test_id("postalCode").fill("700000")
    start = time.perf_counter()
    page.get_by_test_id("continue").click()
    expect(page).to_have_url(re.compile(r"checkout-step-two\.html"))
    assert time.perf_counter() - start <= 2.0, "chuyen buoc thanh toan vuot 2 giay"


def test_R06_2_khong_vo_bo_cuc_man_hinh_di_dong(page, login_as):
    page.set_viewport_size({"width": 360, "height": 740})
    LoginPage(page).open()
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
    inv = login_as()
    expect(inv.title).to_be_visible()
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")


def test_R06_3_dang_nhap_bang_ban_phim(page):
    LoginPage(page).open()
    page.get_by_test_id("username").focus()
    page.keyboard.type("standard_user")
    page.keyboard.press("Tab")
    page.keyboard.type("secret_sauce")
    page.keyboard.press("Enter")
    expect(page.get_by_test_id("title")).to_have_text("Products")


def test_R06_3_anh_san_pham_co_nhan_alt(inventory):
    for img in inventory.images.all():
        assert (img.get_attribute("alt") or "").strip(), "anh thieu nhan alt"


@pytest.mark.parametrize(
    "path", ["inventory.html", "cart.html", "checkout-step-two.html"]
)
def test_R06_4_chan_truy_cap_khi_chua_dang_nhap(page, path):
    page.goto(BASE + path)
    expect(LoginPage(page).login_button).to_be_visible()

@pytest.mark.xfail(reason="Swag Labs sập (trang trắng) khi cart-contents trong localStorage không phải JSON hợp lệ")
def test_R06_4_du_lieu_gio_hang_bat_thuong(inventory, page):
    page.evaluate("localStorage.setItem('cart-contents', 'khong-phai-json')")
    page.reload()
    expect(page.get_by_test_id("title")).to_be_visible()
