import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture(scope="session", autouse=True)
def use_data_test(playwright):
    # Swag Labs đánh dấu phần tử bằng thuộc tính data-test
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def inventory(page):
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")
    return InventoryPage(page)
