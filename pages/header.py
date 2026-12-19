from playwright.sync_api import expect


class Header:
    """Menu va bieu tuong gio hang, xuat hien tren moi trang sau khi dang nhap."""

    def __init__(self, page):
        self.page = page
        self.badge = page.get_by_test_id("shopping-cart-badge")

    def open_menu(self):
        self.page.locator("#react-burger-menu-btn").click()
        expect(self.page.locator(".bm-menu-wrap")).to_have_attribute(
            "aria-hidden", "false"
        )
        self.page.wait_for_timeout(700)  # doi hieu ung truot cua menu

    def logout(self):
        self.open_menu()
        self.page.locator("#logout_sidebar_link").dispatch_event("click")

    def reset_app_state(self):
        self.open_menu()
        self.page.locator("#reset_sidebar_link").dispatch_event("click")

    def open_cart(self):
        self.page.get_by_test_id("shopping-cart-link").click()