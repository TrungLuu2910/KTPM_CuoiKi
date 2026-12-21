"""R04 - Thanh toan (Checkout)"""
import re

import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import BACKPACK, BIKE_LIGHT, FLEECE, ONESIE

tc = pytest.mark.tc
STEP_ONE = re.compile(r"checkout-step-one\.html")
STEP_TWO = re.compile(r"checkout-step-two\.html")


@tc("TC_TT_01")
def test_R04_1_tu_gio_hang_sang_buoc_1(to_step_one, page):
    to_step_one(BACKPACK)
    expect(page).to_have_url(STEP_ONE)


@pytest.mark.parametrize(
    "first, last, postal, message",
    [
        pytest.param("", "", "", "First Name is required", marks=tc("TC_TT_03")),
        pytest.param("", "Nguyen", "700000", "First Name is required", marks=tc("TC_TT_04")),
        pytest.param("An", "", "700000", "Last Name is required", marks=tc("TC_TT_05")),
        pytest.param("An", "", "", "Last Name is required", marks=tc("TC_TT_06")),
        pytest.param("An", "Nguyen", "", "Postal Code is required", marks=tc("TC_TT_07")),
    ],
    ids=["trong-3-truong", "thieu-first", "thieu-last", "chi-co-first", "thieu-zip"],
)
def test_R04_1_bat_buoc_nhap(to_step_one, page, first, last, postal, message):
    checkout = to_step_one(BACKPACK)
    checkout.fill_info(first, last, postal)
    expect(checkout.error).to_contain_text(f"Error: {message}")
    expect(page).to_have_url(STEP_ONE)


@pytest.mark.parametrize(
    "first, last, postal",
    [
        pytest.param("An", "Nguyen", "700000", marks=tc("TC_TT_02")),
        pytest.param("Văn An", "Nguyễn", "700000", marks=tc("TC_TT_09")),
        pytest.param("John", "Smith", "SW1A 1AA", marks=tc("TC_TT_11")),
        pytest.param("A", "B", "1", marks=tc("TC_TT_12")),
        pytest.param("An", "Le", "12", marks=tc("TC_TT_13")),
        pytest.param("a" * 256, "Nguyen", "700000", marks=tc("TC_TT_14")),
    ],
    ids=["hop-le", "tieng-viet", "zip-chu-so", "1-ky-tu", "2-ky-tu", "first-256-ky-tu"],
)
def test_R04_1_thong_tin_hop_le_sang_buoc_2(to_step_one, page, first, last, postal):
    checkout = to_step_one(BACKPACK)
    checkout.fill_info(first, last, postal)
    expect(page).to_have_url(STEP_TWO)


@pytest.mark.smoke
@tc("TC_TT_15")
def test_R04_2_hai_san_pham_vi_du_trong_yeu_cau(to_step_one, page):
    checkout = to_step_one(BACKPACK, BIKE_LIGHT)
    checkout.fill_info("An", "Nguyen", "700000")
    expect(page).to_have_url(STEP_TWO)
    expect(checkout.subtotal).to_have_text("Item total: $39.98")
    expect(checkout.tax).to_have_text("Tax: $3.20")
    expect(checkout.total).to_have_text("Total: $43.18")


@pytest.mark.parametrize(
    "slug, name, item_total, tax, total",
    [
        pytest.param(ONESIE, "Sauce Labs Onesie", "$7.99", "$0.64", "$8.63", marks=tc("TC_TT_16")),
        pytest.param(BACKPACK, "Sauce Labs Backpack", "$29.99", "$2.40", "$32.39", marks=tc("TC_TT_17")),
        pytest.param(FLEECE, "Sauce Labs Fleece Jacket", "$49.99", "$4.00", "$53.99", marks=tc("TC_TT_18")),
    ],
    ids=["gia-thap-nhat", "gia-trung-binh", "gia-cao-nhat"],
)
def test_R04_2_mot_san_pham(to_step_one, slug, name, item_total, tax, total):
    checkout = to_step_one(slug)
    checkout.fill_info("An", "Nguyen", "700000")
    expect(checkout.names).to_have_text([name])
    expect(checkout.subtotal).to_have_text(f"Item total: {item_total}")
    expect(checkout.tax).to_have_text(f"Tax: {tax}")
    expect(checkout.total).to_have_text(f"Total: {total}")


@tc("TC_TT_19")
def test_R04_2_du_6_san_pham(inventory, to_step_one):
    inventory.add_all()
    checkout = to_step_one()
    checkout.fill_info("An", "Nguyen", "700000")
    expect(checkout.names).to_have_count(6)
    expect(checkout.subtotal).to_have_text("Item total: $129.94")
    expect(checkout.tax).to_have_text("Tax: $10.40")
    expect(checkout.total).to_have_text("Total: $140.34")


@tc("TC_TT_20")
def test_R04_2_tinh_lai_sau_khi_bo_bot_san_pham(to_step_one, page):
    checkout = to_step_one(BACKPACK, BIKE_LIGHT)
    checkout.cancel()
    cart = CartPage(page)
    cart.remove(BIKE_LIGHT)
    cart.checkout()
    checkout.fill_info("An", "Nguyen", "700000")
    expect(checkout.subtotal).to_have_text("Item total: $29.99")
    expect(checkout.tax).to_have_text("Tax: $2.40")
    expect(checkout.total).to_have_text("Total: $32.39")


@pytest.mark.smoke
@tc("TC_TT_23")
def test_R04_3_hoan_tat_don_hang(to_step_one, page):
    checkout = to_step_one(BACKPACK)
    checkout.fill_info("An", "Nguyen", "700000")
    checkout.finish()
    expect(page).to_have_url(re.compile(r"checkout-complete\.html"))
    expect(checkout.complete).to_have_text("Thank you for your order!")


@tc("TC_TT_24")
def test_R04_3_gio_rong_sau_khi_hoan_tat(inventory, to_step_one, page):
    checkout = to_step_one(BACKPACK)
    checkout.fill_info("An", "Nguyen", "700000")
    checkout.finish()
    expect(inventory.badge).to_have_count(0)
    inventory.open_cart()
    expect(CartPage(page).items).to_have_count(0)


@tc("TC_TT_25")
def test_R04_3_back_home(inventory, to_step_one, page):
    checkout = to_step_one(BACKPACK)
    checkout.fill_info("An", "Nguyen", "700000")
    checkout.finish()
    checkout.back_home()
    expect(page).to_have_url(re.compile(r"/inventory\.html"))
    expect(inventory.add_buttons).to_have_count(6)


@pytest.mark.smoke
@tc("TC_TT_26")
def test_R04_3_luong_mua_hang_dau_cuoi(inventory, page):
    inventory.add(BACKPACK)
    inventory.add(BIKE_LIGHT)
    inventory.open_cart()
    checkout = CheckoutPage(page)
    checkout.start()
    checkout.fill_info("An", "Nguyen", "700000")
    expect(checkout.total).to_have_text("Total: $43.18")
    checkout.finish()
    expect(checkout.complete).to_have_text("Thank you for your order!")
    expect(inventory.badge).to_have_count(0)


@tc("TC_TT_29")
def test_R04_4_huy_o_buoc_1(inventory, to_step_one, page):
    checkout = to_step_one(BACKPACK)
    checkout.cancel()
    expect(page).to_have_url(re.compile(r"/cart\.html"))
    expect(inventory.badge).to_have_text("1")


@tc("TC_TT_30")
def test_R04_4_huy_o_buoc_2(inventory, to_step_one, page):
    checkout = to_step_one(BACKPACK)
    checkout.fill_info("An", "Nguyen", "700000")
    checkout.cancel()
    expect(page).to_have_url(re.compile(r"/inventory\.html"))
    expect(inventory.badge).to_have_text("1")
