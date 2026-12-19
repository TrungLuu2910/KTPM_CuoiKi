import pytest
from playwright.sync_api import expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

expect.set_options(timeout=10_000)  # performance_glitch_user cham hon binh thuong


@pytest.fixture(scope="session", autouse=True)
def use_data_test(playwright):
    # Swag Labs danh dau phan tu bang thuoc tinh data-test
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def login_as(page):
    def _login(user="standard_user", password="secret_sauce"):
        login = LoginPage(page)
        login.open()
        login.login(user, password)
        return InventoryPage(page)

    return _login


@pytest.fixture
def inventory(login_as):
    inv = login_as("standard_user")
    expect(inv.title).to_have_text("Products")
    return inv
