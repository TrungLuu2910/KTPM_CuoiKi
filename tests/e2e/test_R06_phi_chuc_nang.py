"""R06 - Yeu cau phi chuc nang.
Khong tu dong hoa: TC_PCN_05 (Edge), TC_PCN_12 (mua hang chi bang ban phim),
TC_PCN_14 (do tuong phan mau) - kiem thu thu cong."""
import re
import time

import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.inventory_page import BACKPACK
from pages.login_page import LoginPage

BASE = "https://www.saucedemo.com/"
tc = pytest.mark.tc
LIMIT = 2.0  # giay


def _chi_chromium(browser_name):
    if browser_name != "chromium":
        pytest.skip("Do thoi gian chi do tren Chromium de on dinh")


def _dang_nhap_do_thoi_gian(page, user):
    login = LoginPage(page)
    login.open()
    page.get_by_test_id("username").fill(user)
    page.get_by_test_id("password").fill("secret_sauce")
    start = time.perf_counter()
    login.login_button.click()
    expect(page.get_by_test_id("title")).to_be_visible()
    return time.perf_counter() - start


@pytest.mark.perf
@tc("TC_PCN_01")
def test_R06_1_tai_trang_san_pham(page, browser_name):
    _chi_chromium(browser_name)
    assert _dang_nhap_do_thoi_gian(page, "standard_user") <= LIMIT


@pytest.mark.perf
@tc("TC_PCN_02")
def test_R06_1_chuyen_buoc_thanh_toan(to_step_one, page, browser_name):
    _chi_chromium(browser_name)
    to_step_one(BACKPACK)
    page.get_by_test_id("firstName").fill("An")
    page.get_by_test_id("lastName").fill("Nguyen")
    page.get_by_test_id("postalCode").fill("700000")
    start = time.perf_counter()
    page.get_by_test_id("continue").click()
    expect(page).to_have_url(re.compile(r"checkout-step-two\.html"))
    assert time.perf_counter() - start <= LIMIT


@pytest.mark.perf
@tc("TC_PCN_03")
@pytest.mark.xfail(reason="performance_glitch_user cham co chu dich (> 2 giay)", strict=False)
def test_R06_1_performance_glitch_user(page, browser_name):
    _chi_chromium(browser_name)
    assert _dang_nhap_do_thoi_gian(page, "performance_glitch_user") <= LIMIT


@pytest.mark.tc_by_browser(chromium="TC_PCN_04", firefox="TC_PCN_06", webkit="TC_PCN_07")
def test_R06_2_luong_mua_hang_tren_trinh_duyet(to_step_one, page):
    checkout = to_step_one(BACKPACK)
    checkout.fill_info("An", "Nguyen", "700000")
    checkout.finish()
    expect(checkout.complete).to_have_text("Thank you for your order!")


def _khong_tran_ngang(page):
    return page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")


@pytest.mark.parametrize(
    "width",
    [
        pytest.param(359, marks=[tc("TC_PCN_08"), pytest.mark.xfail(
            reason="Ngoai pham vi yeu cau R06.2 (< 360 px): chi ghi nhan", strict=False)]),
        pytest.param(360, marks=tc("TC_PCN_09")),
        pytest.param(361, marks=tc("TC_PCN_10")),
    ],
)
def test_R06_2_bo_cuc_man_hinh_di_dong(page, login_as, width):
    page.set_viewport_size({"width": width, "height": 800})
    LoginPage(page).open()
    assert _khong_tran_ngang(page), "trang Login tran ngang"
    inv = login_as()
    expect(inv.title).to_be_visible()
    assert _khong_tran_ngang(page), "trang Products tran ngang"
    inv.add(BACKPACK)
    inv.open_cart()
    assert _khong_tran_ngang(page), "trang Cart tran ngang"
    CartPage(page).checkout()
    expect(page).to_have_url(re.compile(r"checkout-step-one\.html"))
    assert _khong_tran_ngang(page), "trang Checkout tran ngang"


@tc("TC_DN_04", "TC_PCN_11")
def test_R06_3_dang_nhap_chi_bang_ban_phim(page):
    LoginPage(page).open()
    page.get_by_test_id("username").focus()
    page.keyboard.type("standard_user")
    page.keyboard.press("Tab")
    page.keyboard.type("secret_sauce")
    page.keyboard.press("Enter")
    expect(page.get_by_test_id("title")).to_have_text("Products")


@tc("TC_PCN_13")
def test_R06_3_anh_san_pham_co_nhan_alt(inventory):
    for img in inventory.images.all():
        assert (img.get_attribute("alt") or "").strip(), "anh thieu nhan alt"


@pytest.mark.parametrize(
    "path",
    [
        pytest.param("inventory.html", marks=tc("TC_PCN_15")),
        pytest.param("cart.html", marks=tc("TC_PCN_16")),
        pytest.param("checkout-step-two.html", marks=tc("TC_PCN_17")),
    ],
)
def test_R06_4_chan_truy_cap_khi_chua_dang_nhap(page, path):
    page.goto(BASE + path)
    expect(LoginPage(page).login_button).to_be_visible()


@pytest.mark.xfail(
    reason="Swag Labs co the trang tran khi cart-contents trong localStorage bi hong",
    strict=False,
)
@pytest.mark.parametrize(
    "value",
    [
        pytest.param("abc", marks=tc("TC_PCN_18")),
        pytest.param("[999]", marks=tc("TC_PCN_19")),
        pytest.param('{"a":1}', marks=tc("TC_PCN_20")),
    ],
    ids=["khong-phai-json", "id-khong-ton-tai", "sai-kieu-du-lieu"],
)
def test_R06_4_du_lieu_gio_hang_bat_thuong(inventory, page, value):
    page.evaluate("v => localStorage.setItem('cart-contents', v)", value)
    page.reload()
    expect(page.get_by_test_id("title")).to_be_visible()
