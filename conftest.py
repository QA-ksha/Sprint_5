import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--window-size=1300,1200")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

    