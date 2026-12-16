import re

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage


@pytest.mark.smoke
def test_login_success(page, inventory):
    expect(page).to_have_url(re.compile(r"inventory\.html"))


@pytest.mark.parametrize(
    "username, password, message",
    [
        ("standard_user", "sai_mat_khau", "Username and password do not match"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
        ("locked_out_user", "secret_sauce", "locked out"),
    ],
    ids=["sai-mat-khau", "thieu-username", "thieu-password", "bi-khoa"],
)
def test_login_fail(page, username, password, message):
    login = LoginPage(page)
    login.open()
    login.login(username, password)
    expect(login.error).to_contain_text(message)
