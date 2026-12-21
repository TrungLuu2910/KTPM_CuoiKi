import csv
import os

import pytest
from playwright.sync_api import expect

from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

expect.set_options(timeout=10_000)  # performance_glitch_user cham hon binh thuong


def tcs_of(item):
    """Ma TC cua TV2 gan cho ca tu dong (marker tc va tc_by_browser)."""
    codes = []
    for m in item.iter_markers("tc"):
        codes.extend(m.args)
    callspec = getattr(item, "callspec", None)
    browser = callspec.params.get("browser_name") if callspec else None
    for m in item.iter_markers("tc_by_browser"):
        if browser in m.kwargs:
            codes.append(m.kwargs[browser])
    return codes


def pytest_collection_modifyitems(config, items):
    """Ghi bang ghep 'ma TC <-> ca tu dong' ra reports/tc_map.csv."""
    rows = sorted((c, item.nodeid) for item in items for c in tcs_of(item))
    os.makedirs("reports", exist_ok=True)
    with open("reports/tc_map.csv", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["ma_tc", "test"])
        writer.writerows(rows)


@pytest.fixture(autouse=True)
def ghi_ma_tc(request):
    codes = tcs_of(request.node)
    if codes:  # di kem trong file JUnit de tong hop ket qua theo ma TC
        request.node.user_properties.append(("tc", ",".join(codes)))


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


@pytest.fixture
def to_step_one(inventory):
    """Them cac san pham (neu co), mo gio hang, bam Checkout -> buoc 1."""

    def _go(*slugs):
        for slug in slugs:
            inventory.add(slug)
        inventory.open_cart()
        checkout = CheckoutPage(inventory.page)
        checkout.start()
        return checkout

    return _go
