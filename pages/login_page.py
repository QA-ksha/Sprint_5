from pages.base_page import BasePage
from locators.locators import LoginPageLocators
from data.urls import URLS


class LoginPage(BasePage):
    def open_login_page(self):
        self.open_page(URLS.LOGIN_PAGE_URL)

    def fill_email_field(self, email):
        self.send_keys_to_input(LoginPageLocators.EMAIL_FIELD, email)

    def fill_password_field(self, password):
        self.send_keys_to_input(LoginPageLocators.PASSWORD_FIELD, password)

    def click_login_button(self):
        self.click_to_element(LoginPageLocators.LOGIN_BUTTON)

    def login(self, email, password):
        self.fill_email_field(email)
        self.fill_password_field(password)
        self.click_login_button()

    def click_login_link(self):
        self.click_to_element(LoginPageLocators.LOGIN_LINK)

    def wait_for_login_title(self):
        self.wait_visibility_of_element(LoginPageLocators.LOGIN_TITLE)

    def get_login_title_text(self):
        return self.get_text_from_element(LoginPageLocators.LOGIN_TITLE)

    def is_login_page_opened(self):
        return self.is_element_visible(LoginPageLocators.LOGIN_TITLE)
    