class LoginPage:
    URL = "https://www.saucedemo.com/"

    def __init__(self, page):
        self.page = page
        self.error = page.get_by_test_id("error")
        self.login_button = page.get_by_test_id("login-button")

    def open(self):
        self.page.goto(self.URL)

    def login(self, username, password):
        self.page.get_by_test_id("username").fill(username)
        self.page.get_by_test_id("password").fill(password)
        self.login_button.click()
