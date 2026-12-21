"""R01 - Dang nhap & Phien"""
import re

import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.header import Header
from pages.inventory_page import BACKPACK
from pages.login_page import LoginPage

BASE = "https://www.saucedemo.com/"
tc = pytest.mark.tc
NO_MATCH = "Epic sadface: Username and password do not match any user in this service"


@pytest.mark.smoke
@pytest.mark.parametrize(
    "user",
    [
        pytest.param("standard_user", marks=tc("TC_DN_01")),
        pytest.param("problem_user", marks=tc("TC_DN_02")),
        pytest.param("performance_glitch_user", marks=tc("TC_DN_03")),
    ],
)
def test_R01_1_dang_nhap_hop_le(login_as, page, user):
    inv = login_as(user)
    expect(page).to_have_url(re.compile(r"/inventory\.html"))
    expect(inv.title).to_have_text("Products")
    expect(inv.items).to_have_count(6)


@pytest.mark.parametrize(
    "username, password, message",
    [
        pytest.param("", "", "Username is required", marks=tc("TC_DN_05")),
        pytest.param("", "secret_sauce", "Username is required", marks=tc("TC_DN_06")),
        pytest.param("standard_user", "", "Password is required", marks=tc("TC_DN_07")),
    ],
    ids=["trong-ca-hai", "thieu-username", "thieu-password"],
)
def test_R01_2_bat_buoc_nhap(page, username, password, message):
    login = LoginPage(page)
    login.open()
    login.login(username, password)
    expect(login.error).to_contain_text(f"Epic sadface: {message}")
    expect(login.login_button).to_be_visible()


@tc("TC_DN_08")
def test_R01_2_dong_thong_bao_roi_dang_nhap_lai(page, login_as):
    login = LoginPage(page)
    login.open()
    login.login("", "")
    expect(login.error).to_be_visible()
    page.get_by_test_id("error-button").click()
    expect(login.error).to_have_count(0)
    inv = login_as("standard_user", "secret_sauce")
    expect(inv.title).to_have_text("Products")


@pytest.mark.parametrize(
    "username, password",
    [
        pytest.param("invalid_user", "secret_sauce", marks=tc("TC_DN_09")),
        pytest.param("standard_user", "wrong_pass", marks=tc("TC_DN_10")),
        pytest.param("invalid_user", "wrong_pass", marks=tc("TC_DN_11")),
        pytest.param("' OR '1'='1", "' OR '1'='1", marks=tc("TC_DN_16")),
        pytest.param("s", "secret_sauce", marks=tc("TC_DN_17")),
        pytest.param("st", "secret_sauce", marks=tc("TC_DN_18")),
        pytest.param("a" * 256, "secret_sauce", marks=tc("TC_DN_19")),
    ],
    ids=["user-khong-ton-tai", "sai-password", "sai-ca-hai", "sql-injection",
         "user-1-ky-tu", "user-2-ky-tu", "user-256-ky-tu"],
)
def test_R01_3_sai_thong_tin(page, username, password):
    login = LoginPage(page)
    login.open()
    login.login(username, password)
    expect(login.error).to_contain_text(NO_MATCH)
    expect(login.login_button).to_be_visible()


@tc("TC_DN_20")
def test_R01_4_tai_khoan_bi_khoa(page):
    login = LoginPage(page)
    login.open()
    login.login("locked_out_user", "secret_sauce")
    expect(login.error).to_contain_text("Epic sadface: Sorry, this user has been locked out.")
    expect(login.login_button).to_be_visible()


@tc("TC_DN_22")
def test_R01_5_dang_xuat_tu_trang_san_pham(inventory, page):
    Header(page).logout()
    expect(LoginPage(page).login_button).to_be_visible()
    expect(page).to_have_url(BASE)
    expect(page.get_by_test_id("username")).to_have_value("")
    expect(page.get_by_test_id("password")).to_have_value("")


@tc("TC_DN_23")
def test_R01_5_dang_xuat_tu_trang_gio_hang(inventory, page):
    inventory.add(BACKPACK)
    inventory.open_cart()
    CartPage(page).logout()
    expect(LoginPage(page).login_button).to_be_visible()
    expect(page).to_have_url(BASE)


@tc("TC_DN_24")
def test_R01_5_vao_trang_noi_bo_sau_dang_xuat(inventory, page):
    Header(page).logout()
    page.goto(BASE + "inventory.html")
    login = LoginPage(page)
    expect(login.login_button).to_be_visible()
    expect(login.error).to_contain_text(
        "You can only access '/inventory.html' when you are logged in."
    )


@tc("TC_DN_25")
def test_R01_5_nhan_back_sau_dang_xuat(inventory, page):
    Header(page).logout()
    page.go_back()
    expect(LoginPage(page).login_button).to_be_visible()
    expect(inventory.title).to_have_count(0)
