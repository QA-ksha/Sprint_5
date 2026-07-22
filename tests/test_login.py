from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.forgot_password_page import ForgotPasswordPage
from data.data import Person


class TestLogin:

    def test_login_from_main_page_button(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)

        main_page.open_main_page()
        main_page.click_login_account_button()
        login_page.login(Person.EMAIL, Person.PASSWORD)

        assert main_page.is_main_page_opened()

    def test_login_from_personal_account_button(self, driver):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)

        main_page.open_main_page()
        main_page.click_personal_account_button()
        login_page.login(Person.EMAIL, Person.PASSWORD)

        assert main_page.is_main_page_opened()

    def test_login_from_registration_form(self, driver):
        main_page = MainPage(driver)
        register_page = RegisterPage(driver)
        login_page = LoginPage(driver)

        register_page.open_register_page()
        register_page.click_login_link()
        login_page.login(Person.EMAIL, Person.PASSWORD)

        assert main_page.is_main_page_opened()

    def test_login_from_forgot_password_form(self, driver):
        main_page = MainPage(driver)
        forgot_password_page = ForgotPasswordPage(driver)
        login_page = LoginPage(driver)

        forgot_password_page.open_forgot_password_page()
        forgot_password_page.click_login_link()
        login_page.login(Person.EMAIL, Person.PASSWORD)

        assert main_page.is_main_page_opened()

        