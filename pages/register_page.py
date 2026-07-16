from pages.base_page import BasePage
from locators.locators import RegisterPageLocators
from data.urls import URLS


class RegisterPage(BasePage):
    def open_register_page(self):
        self.open_page(URLS.REGISTER_PAGE_URL)

    def fill_name_field(self, name):
        self.send_keys_to_input(RegisterPageLocators.NAME_FIELD, name)

    def fill_email_field(self, email):
        self.send_keys_to_input(RegisterPageLocators.EMAIL_FIELD, email)

    def fill_password_field(self, password):
        self.send_keys_to_input(RegisterPageLocators.PASSWORD_FIELD, password)

    def click_register_button(self):
        self.click_to_element(RegisterPageLocators.REGISTER_BUTTON)

    def click_login_link(self):
        self.click_to_element(RegisterPageLocators.LOGIN_LINK)

    def register(self, name, email, password):
        self.fill_name_field(name)
        self.fill_email_field(email)
        self.fill_password_field(password)
        self.click_register_button()

    def wait_for_error_message(self):
        self.wait_visibility_of_element(RegisterPageLocators.ERROR_MESSAGE)

    def get_error_message_text(self):
        return self.get_text_from_element(RegisterPageLocators.ERROR_MESSAGE)

    def is_error_message_visible(self):
        return self.is_element_visible(RegisterPageLocators.ERROR_MESSAGE)
    