class InventoryPage:
    def __init__(self, page):
        self.page = page
        self.badge = page.get_by_test_id("shopping-cart-badge")
        self.prices = page.get_by_test_id("inventory-item-price")

    def add(self, slug):
        self.page.get_by_test_id(f"add-to-cart-{slug}").click()

    def remove(self, slug):
        self.page.get_by_test_id(f"remove-{slug}").click()

    def sort(self, value):
        self.page.get_by_test_id("product-sort-container").select_option(value)

    def price_values(self):
        return [float(t.replace("$", "")) for t in self.prices.all_inner_texts()]

    def open_cart(self):
        self.page.get_by_test_id("shopping-cart-link").click()
