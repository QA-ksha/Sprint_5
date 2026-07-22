from pages.base_page import BasePage
from locators.locators import ProfilePageLocators
from data.urls import URLS


class ProfilePage(BasePage):
    def open_profile_page(self):
        self.open_page(URLS.PROFILE_PAGE_URL)

    def click_logout_button(self):
        self.click_to_element(ProfilePageLocators.LOGOUT_BUTTON)

    def wait_for_profile_page_opened(self):
        self.wait_visibility_of_element(ProfilePageLocators.PROFILE_DESCRIPTION)

    def is_profile_page_opened(self):
        return self.is_element_visible(ProfilePageLocators.PROFILE_DESCRIPTION)

    def click_order_history_button(self):
        self.click_to_element(ProfilePageLocators.ORDER_HISTORY_BUTTON)
        