from pages.header import Header

BACKPACK = "sauce-labs-backpack"
BIKE_LIGHT = "sauce-labs-bike-light"
ONESIE = "sauce-labs-onesie"
FLEECE = "sauce-labs-fleece-jacket"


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

    def add_all(self, except_slug=None):
        ids = [b.get_attribute("data-test") for b in self.add_buttons.all()]
        for data_test in ids:
            if except_slug and data_test == f"add-to-cart-{except_slug}":
                continue
            self.page.get_by_test_id(data_test).click()

    def open_detail(self, name):
        self.names.filter(has_text=name).first.click()

    def sort(self, value):
        """value: az, za, lohi, hilo"""
        self.page.get_by_test_id("product-sort-container").select_option(value)

    def name_list(self):
        return self.names.all_inner_texts()

    def price_list(self):
        return [float(t.replace("$", "")) for t in self.prices.all_inner_texts()]
