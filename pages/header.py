class Header:
    """Menu va bieu tuong gio hang, xuat hien tren moi trang sau khi dang nhap."""

    def __init__(self, page):
        self.page = page
        self.badge = page.get_by_test_id("shopping-cart-badge")

    def open_menu(self):
        self.page.locator("#react-burger-menu-btn").click()

    def logout(self):
        self.open_menu()
        self.page.get_by_test_id("logout-sidebar-link").click()

    def reset_app_state(self):
        self.open_menu()
        self.page.get_by_test_id("reset-sidebar-link").click()

    def open_cart(self):
        self.page.get_by_test_id("shopping-cart-link").click()
