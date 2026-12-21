class CheckoutPage:
    def __init__(self, page):
        self.page = page
        self.error = page.get_by_test_id("error")
        self.names = page.get_by_test_id("inventory-item-name")
        self.subtotal = page.get_by_test_id("subtotal-label")
        self.tax = page.get_by_test_id("tax-label")
        self.total = page.get_by_test_id("total-label")
        self.complete = page.get_by_test_id("complete-header")

    def start(self):
        self.page.get_by_test_id("checkout").click()

    def fill_info(self, first, last, postal):
        self.page.get_by_test_id("firstName").fill(first)
        self.page.get_by_test_id("lastName").fill(last)
        self.page.get_by_test_id("postalCode").fill(postal)
        self.page.get_by_test_id("continue").click()

    def cancel(self):
        self.page.get_by_test_id("cancel").click()

    def finish(self):
        self.page.get_by_test_id("finish").click()

    def back_home(self):
        self.page.get_by_test_id("back-to-products").click()
