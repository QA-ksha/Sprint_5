from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.forgot_password_page import ForgotPasswordPage
from data.data import Person


class TestLogin:
    def setup_driver(self):
        options = Options()
        options.add_argument("--window-size=1300,1200")
        return webdriver.Chrome(options=options)

    def test_login_from_main_page_button(self):
        driver = self.setup_driver()
        try:
            main_page = MainPage(driver)
            login_page = LoginPage(driver)

            main_page.open_main_page()
            main_page.click_login_account_button()
            login_page.login(Person.EMAIL, Person.PASSWORD)

            WebDriverWait(driver, 10).until(
                EC.url_to_be("https://stellarburgers.education-services.ru/")
            )
            assert login_page.get_current_url() == "https://stellarburgers.education-services.ru/"
        finally:
            driver.quit()

    def test_login_from_personal_account_button(self):
        driver = self.setup_driver()
        try:
            main_page = MainPage(driver)
            login_page = LoginPage(driver)

            main_page.open_main_page()
            main_page.click_personal_account_button()
            login_page.login(Person.EMAIL, Person.PASSWORD)

            WebDriverWait(driver, 10).until(
                EC.url_to_be("https://stellarburgers.education-services.ru/")
            )
            assert login_page.get_current_url() == "https://stellarburgers.education-services.ru/"
        finally:
            driver.quit()

    def test_login_from_registration_form(self):
        driver = self.setup_driver()
        try:
            register_page = RegisterPage(driver)
            login_page = LoginPage(driver)

            register_page.open_register_page()
            register_page.click_login_link()
            login_page.login(Person.EMAIL, Person.PASSWORD)

            WebDriverWait(driver, 10).until(
                EC.url_to_be("https://stellarburgers.education-services.ru/")
            )
            assert login_page.get_current_url() == "https://stellarburgers.education-services.ru/"
        finally:
            driver.quit()

    def test_login_from_forgot_password_form(self):
        driver = self.setup_driver()
        try:
            forgot_password_page = ForgotPasswordPage(driver)
            login_page = LoginPage(driver)

            forgot_password_page.open_forgot_password_page()
            forgot_password_page.click_login_link()
            login_page.login(Person.EMAIL, Person.PASSWORD)

            WebDriverWait(driver, 10).until(
                EC.url_to_be("https://stellarburgers.education-services.ru/")
            )
            assert login_page.get_current_url() == "https://stellarburgers.education-services.ru/"
        finally:
            driver.quit()
            