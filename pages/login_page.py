from selenium.webdriver.common.by import By
from pages.base_page import Page


class LoginPage(Page):

    EMAIL_INPUT = (By.CSS_SELECTOR, "#username")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "#password")
    CONTINUE_BTN = (By.CSS_SELECTOR, 'button[data-action-button-primary="true"]')


    def open_login_page(self):
        self.open_url("https://qahw.kandji.io/")

        # ===== UI VERIFICATIONS =====

    def verify_email_visible(self):
        self.wait_for_element_visible(self.EMAIL_INPUT)


    def verify_password_visible(self):
        self.wait_for_element_visible(self.PASSWORD_INPUT)


    def verify_continue_button_clickable(self):
        self.wait_for_element_clickable(self.CONTINUE_BTN)



        # ===== LOGIN FLOW (KEPT, BUT NOT USED NOW) =====

    def enter_email(self, email):
        self.input_text(email, self.EMAIL_INPUT)


    def enter_password(self, password):
        self.input_text(password, self.PASSWORD_INPUT)


    def click_continue(self):
        self.wait_for_element_clickable(self.CONTINUE_BTN)

