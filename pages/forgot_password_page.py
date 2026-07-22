from pages.base_page import BasePage
from locators.locators import ForgotPasswordPageLocators
from data.urls import URLS


class ForgotPasswordPage(BasePage):
    def open_forgot_password_page(self):
        self.open_page(URLS.FORGOT_PASSWORD_PAGE_URL)

    def click_login_link(self):
        self.click_to_element(ForgotPasswordPageLocators.LOGIN_LINK)

    def is_login_link_visible(self):
        return self.is_element_visible(ForgotPasswordPageLocators.LOGIN_LINK)