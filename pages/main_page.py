from pages.base_page import BasePage
from locators.locators import MainPageLocators
from data.urls import URLS


class MainPage(BasePage):
    def open_main_page(self):
        self.open_page(URLS.MAIN_PAGE_URL)

    def click_login_account_button(self):
        self.click_to_element(MainPageLocators.LOGIN_ACCOUNT_BUTTON)

    def click_personal_account_button(self):
        self.click_to_element(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

    def click_constructor_button(self):
        self.click_to_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    def click_logo_button(self):
        self.click_to_element(MainPageLocators.LOGO_BUTTON)

    def click_buns_tab(self):
        self.click_to_element(MainPageLocators.BUNS_TAB)

    def click_sauces_tab(self):
        self.click_to_element(MainPageLocators.SAUCES_TAB)

    def click_fillings_tab(self):
        self.click_to_element(MainPageLocators.FILLINGS_TAB)

    def wait_for_buns_section(self):
        self.wait_visibility_of_element(MainPageLocators.BUNS_SECTION_TITLE)

    def wait_for_sauces_section(self):
        self.wait_visibility_of_element(MainPageLocators.SAUCES_SECTION_TITLE)

    def wait_for_fillings_section(self):
        self.wait_visibility_of_element(MainPageLocators.FILLINGS_SECTION_TITLE)

    def is_main_page_opened(self):
        self.wait_visibility_of_element(MainPageLocators.MAKE_ORDER_BUTTON)
        return self.is_element_visible(MainPageLocators.MAKE_ORDER_BUTTON)

    def is_buns_section_visible(self):
        return self.is_element_visible(MainPageLocators.BUNS_SECTION_TITLE)

    def is_sauces_section_visible(self):
        return self.is_element_visible(MainPageLocators.SAUCES_SECTION_TITLE)

    def is_fillings_section_visible(self):
        return self.is_element_visible(MainPageLocators.FILLINGS_SECTION_TITLE)

    def is_buns_tab_active(self):
        return self.is_element_visible(MainPageLocators.ACTIVE_BUNS_TAB)

    def is_sauces_tab_active(self):
        return self.is_element_visible(MainPageLocators.ACTIVE_SAUCES_TAB)

    def is_fillings_tab_active(self):
        return self.is_element_visible(MainPageLocators.ACTIVE_FILLINGS_TAB)
    
    