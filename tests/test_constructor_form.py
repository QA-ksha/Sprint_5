from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.main_page import MainPage


class TestConstructorForm:
    def setup_driver(self):
        options = Options()
        options.add_argument("--window-size=1300,1200")
        return webdriver.Chrome(options=options)

    def test_go_to_buns_section(self):
        driver = self.setup_driver()
        try:
            main_page = MainPage(driver)

            main_page.open_main_page()
            main_page.click_sauces_tab()
            main_page.click_buns_tab()

            main_page.wait_for_buns_section()
            assert main_page.is_buns_section_visible()
        finally:
            driver.quit()

    def test_go_to_sauces_section(self):
        driver = self.setup_driver()
        try:
            main_page = MainPage(driver)

            main_page.open_main_page()
            main_page.click_sauces_tab()

            main_page.wait_for_sauces_section()
            assert main_page.is_sauces_section_visible()
        finally:
            driver.quit()

    def test_go_to_fillings_section(self):
        driver = self.setup_driver()
        try:
            main_page = MainPage(driver)

            main_page.open_main_page()
            main_page.click_fillings_tab()

            main_page.wait_for_fillings_section()
            assert main_page.is_fillings_section_visible()
        finally:
            driver.quit()
            