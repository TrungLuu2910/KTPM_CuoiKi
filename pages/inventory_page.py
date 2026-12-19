from pages.header import Header

BACKPACK = "sauce-labs-backpack"
BIKE_LIGHT = "sauce-labs-bike-light"


class InventoryPage(Header):
    def __init__(self, page):
        super().__init__(page)
        self.title = page.get_by_test_id("title")
        self.items = page.get_by_test_id("inventory-item")
        self.names = page.get_by_test_id("inventory-item-name")
        self.descriptions = page.get_by_test_id("inventory-item-desc")
        self.prices = page.get_by_test_id("inventory-item-price")
        self.add_buttons = page.locator('[data-test^="add-to-cart"]')
        self.images = page.locator(".inventory_item_img img")

    def add(self, slug):
        self.page.get_by_test_id(f"add-to-cart-{slug}").click()

    def remove(self, slug):
        self.page.get_by_test_id(f"remove-{slug}").click()

    def sort(self, value):
        """value: az, za, lohi, hilo"""
        self.page.get_by_test_id("product-sort-container").select_option(value)

    def name_list(self):
        return self.names.all_inner_texts()

    def price_list(self):
        return [float(t.replace("$", "")) for t in self.prices.all_inner_texts()]
