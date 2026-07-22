import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.main_page import MainPage
from pages.login_page import LoginPage
from data.data import Person


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--window-size=1300,1200")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.fixture
def login_user(driver):
    main_page = MainPage(driver)
    login_page = LoginPage(driver)

    main_page.open_main_page()
    main_page.click_login_account_button()
    login_page.login(Person.EMAIL, Person.PASSWORD)

    return driver


    