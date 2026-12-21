from pages.header import Header


class CartPage(Header):
    def __init__(self, page):
        super().__init__(page)
        self.items = page.get_by_test_id("inventory-item")
        self.names = page.get_by_test_id("inventory-item-name")
        self.descriptions = page.get_by_test_id("inventory-item-desc")
        self.prices = page.get_by_test_id("inventory-item-price")
        self.quantities = page.get_by_test_id("item-quantity")
        self.continue_shopping_button = page.get_by_test_id("continue-shopping")

    def remove(self, slug):
        self.page.get_by_test_id(f"remove-{slug}").click()

    def checkout(self):
        self.page.get_by_test_id("checkout").click()

    def continue_shopping(self):
        self.continue_shopping_button.click()
