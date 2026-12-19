from pages.header import Header


class CartPage(Header):
    def __init__(self, page):
        super().__init__(page)
        self.items = page.get_by_test_id("inventory-item")
        self.names = page.get_by_test_id("inventory-item-name")
        self.quantities = page.get_by_test_id("item-quantity")

    def remove(self, slug):
        self.page.get_by_test_id(f"remove-{slug}").click()

    def checkout(self):
        self.page.get_by_test_id("checkout").click()
