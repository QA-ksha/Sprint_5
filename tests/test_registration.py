from pages.register_page import RegisterPage
from pages.login_page import LoginPage
from data.data import RandomData


class TestRegistration:

    def test_success_registration(self, driver):
        register_page = RegisterPage(driver)
        login_page = LoginPage(driver)

        register_page.open_register_page()
        register_page.register(
            RandomData.generate_user_name(),
            RandomData.generate_email(),
            RandomData.generate_password()
        )

        assert login_page.is_login_page_opened()

    def test_incorrect_password_registration(self, driver):
        register_page = RegisterPage(driver)

        register_page.open_register_page()
        register_page.register(
            RandomData.generate_user_name(),
            RandomData.generate_email(),
            "12345"
        )

        assert register_page.get_error_message_text() == "Некорректный пароль"

        