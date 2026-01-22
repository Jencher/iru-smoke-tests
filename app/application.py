from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.users_page import UsersPage

class Application:
    def __init__(self, driver):
        self.driver = driver
        self.login_page = LoginPage(self.driver)
        self.home_page = HomePage(self.driver)
        self.users_page = UsersPage(self.driver)