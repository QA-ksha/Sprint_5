from pages.main_page import MainPage


class TestConstructorForm:

    def test_go_to_buns_section(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_sauces_tab()
        main_page.click_buns_tab()

        assert main_page.is_buns_tab_active()

    def test_go_to_sauces_section(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_sauces_tab()

        assert main_page.is_sauces_tab_active()

    def test_go_to_fillings_section(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_fillings_tab()

        assert main_page.is_fillings_tab_active()

        