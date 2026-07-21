from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage
from data.data import Person


class TestPersonalAccount:

    def login_user(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)

        main_page.open_main_page()
        main_page.click_login_account_button()
        login_page.login(Person.EMAIL, Person.PASSWORD)

    def test_open_personal_account(self, driver):
        main_page = MainPage(driver)
        profile_page = ProfilePage(driver)

        self.login_user(driver)
        main_page.click_personal_account_button()

        assert profile_page.is_profile_page_opened()

    def test_go_to_constructor_from_personal_account(self, driver):
        main_page = MainPage(driver)
        profile_page = ProfilePage(driver)

        self.login_user(driver)
        main_page.click_personal_account_button()
        profile_page.wait_for_profile_page_opened()

        main_page.click_constructor_button()

        assert main_page.is_buns_section_visible()

    def test_go_to_constructor_by_logo(self, driver):
        main_page = MainPage(driver)
        profile_page = ProfilePage(driver)

        self.login_user(driver)
        main_page.click_personal_account_button()
        profile_page.wait_for_profile_page_opened()

        main_page.click_logo_button()

        assert main_page.is_buns_section_visible()

    def test_logout_from_personal_account(self, driver):
        main_page = MainPage(driver)
        profile_page = ProfilePage(driver)
        login_page = LoginPage(driver)

        self.login_user(driver)
        main_page.click_personal_account_button()
        profile_page.wait_for_profile_page_opened()

        profile_page.click_logout_button()

        assert login_page.is_login_page_opened()

        