from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.register_page import RegisterPage
from pages.login_page import LoginPage
from data.data import RandomData


class TestRegistration:
    def setup_driver(self):
        options = Options()
        options.add_argument("--window-size=1300,1200")
        return webdriver.Chrome(options=options)

    def test_success_registration(self):
        driver = self.setup_driver()
        try:
            register_page = RegisterPage(driver)
            login_page = LoginPage(driver)

            register_page.open_register_page()
            register_page.register(
                RandomData.generate_user_name(),
                RandomData.generate_email(),
                RandomData.generate_password()
            )

            login_page.wait_for_login_title()
            assert login_page.get_login_title_text() == "Вход"
        finally:
            driver.quit()

    def test_incorrect_password_registration(self):
        driver = self.setup_driver()
        try:
            register_page = RegisterPage(driver)

            register_page.open_register_page()
            register_page.register(
                RandomData.generate_user_name(),
                RandomData.generate_email(),
                "12345"
            )

            register_page.wait_for_error_message()
            assert register_page.get_error_message_text() == "Некорректный пароль"
        finally:
            driver.quit()
            