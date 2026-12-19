"""R01 - Dang nhap & Phien"""
import re

import pytest
from playwright.sync_api import expect

from pages.header import Header
from pages.login_page import LoginPage

BASE = "https://www.saucedemo.com/"


@pytest.mark.smoke
@pytest.mark.parametrize(
    "user", ["standard_user", "problem_user", "performance_glitch_user"]
)
def test_R01_1_dang_nhap_hop_le(login_as, page, user):
    inv = login_as(user)
    expect(page).to_have_url(re.compile(r"/inventory\.html"))
    expect(inv.title).to_have_text("Products")


@pytest.mark.parametrize(
    "username, password, message",
    [
        ("", "secret_sauce", "Epic sadface: Username is required"),
        ("standard_user", "", "Epic sadface: Password is required"),
    ],
    ids=["thieu-username", "thieu-password"],
)
def test_R01_2_bat_buoc_nhap(page, username, password, message):
    login = LoginPage(page)
    login.open()
    login.login(username, password)
    expect(login.error).to_contain_text(message)


@pytest.mark.parametrize(
    "username, password",
    [("standard_user", "sai_mat_khau"), ("khong_ton_tai", "secret_sauce")],
    ids=["sai-password", "sai-username"],
)
def test_R01_3_sai_thong_tin(page, username, password):
    login = LoginPage(page)
    login.open()
    login.login(username, password)
    expect(login.error).to_contain_text(
        "Epic sadface: Username and password do not match any user in this service"
    )


def test_R01_4_tai_khoan_bi_khoa(page):
    login = LoginPage(page)
    login.open()
    login.login("locked_out_user", "secret_sauce")
    expect(login.error).to_contain_text(
        "Epic sadface: Sorry, this user has been locked out."
    )


def test_R01_5_dang_xuat_va_chan_truy_cap(inventory, page):
    Header(page).logout()
    login = LoginPage(page)
    expect(login.login_button).to_be_visible()
    expect(page).to_have_url(BASE)
    page.goto(BASE + "inventory.html")
    expect(login.login_button).to_be_visible()
