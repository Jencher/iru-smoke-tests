from selenium.webdriver.common.by import By
from pages.base_page import Page
from support.logger import logger


class HomePage(Page):
    LOGO = (By.CSS_SELECTOR, 'img[alt="Kandji Logo"]')
    USERS_BTN = (By.CSS_SELECTOR, '[data-testid="sidebar-users"]')
    SIDEBAR = (By.CSS_SELECTOR, "[data-testid='sidebar']")


    def open_home_page(self):
        self.open_url("https://qahw.kandji.io/devices?sort_by=&filter=%7B%7D&view_id=25535baf-31e4-427c-9e00-21cf970b5b42")


    def verify_logo_visible(self):
        logger.info("Checking logo visibility")
        self.wait_for_element_visible(self.LOGO)


    def verify_sidebar_presented(self):
        self.wait_for_element_present(self.SIDEBAR)


    def verify_users_btn_clickable(self):
        self.wait_for_element_clickable(self.USERS_BTN)