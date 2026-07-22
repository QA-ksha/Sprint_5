from selenium.webdriver.common.by import By


class MainPageLocators:
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, ".//p[text()='Личный Кабинет']")
    LOGIN_ACCOUNT_BUTTON = (By.XPATH, ".//button[text()='Войти в аккаунт']")
    MAKE_ORDER_BUTTON = (By.XPATH, ".//button[text()='Оформить заказ']")
    CONSTRUCTOR_BUTTON = (By.XPATH, ".//p[text()='Конструктор']")
    LOGO_BUTTON = (By.XPATH, ".//div[contains(@class, 'AppHeader_header__logo')]")

    BUNS_TAB = (By.XPATH, ".//span[text()='Булки']/parent::*")
    SAUCES_TAB = (By.XPATH, ".//span[text()='Соусы']/parent::*")
    FILLINGS_TAB = (By.XPATH, ".//span[text()='Начинки']/parent::*")

    BUNS_SECTION_TITLE = (By.XPATH, ".//h2[text()='Булки']")
    SAUCES_SECTION_TITLE = (By.XPATH, ".//h2[text()='Соусы']")
    FILLINGS_SECTION_TITLE = (By.XPATH, ".//h2[text()='Начинки']")

    ACTIVE_TAB = (By.XPATH, ".//div[contains(@class, 'tab_tab_type_current')]")
    ACTIVE_BUNS_TAB = (By.XPATH, ".//span[text()='Булки']/parent::*[contains(@class, 'tab_tab_type_current')]")
    ACTIVE_SAUCES_TAB = (By.XPATH, ".//span[text()='Соусы']/parent::*[contains(@class, 'tab_tab_type_current')]")
    ACTIVE_FILLINGS_TAB = (By.XPATH, ".//span[text()='Начинки']/parent::*[contains(@class, 'tab_tab_type_current')]")


class LoginPageLocators:
    LOGIN_TITLE = (By.XPATH, ".//h2[text()='Вход']")
    LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти']")
    LOGIN_LINK = (By.XPATH, ".//a[text()='Войти']")
    EMAIL_FIELD = (By.XPATH, ".//label[text()='Email']/following-sibling::input")
    PASSWORD_FIELD = (By.XPATH, ".//input[@type='password']")


class RegisterPageLocators:
    NAME_FIELD = (By.XPATH, ".//label[text()='Имя']/following-sibling::input")
    EMAIL_FIELD = (By.XPATH, ".//label[text()='Email']/following-sibling::input")
    PASSWORD_FIELD = (By.XPATH, ".//input[@type='password']")
    REGISTER_BUTTON = (By.XPATH, ".//button[text()='Зарегистрироваться']")
    ERROR_MESSAGE = (By.XPATH, ".//p[contains(@class, 'input__error')]")
    LOGIN_LINK = (By.XPATH, ".//a[text()='Войти']")


class ForgotPasswordPageLocators:
    LOGIN_LINK = (By.XPATH, ".//a[text()='Войти']")


class ProfilePageLocators:
    LOGOUT_BUTTON = (By.XPATH, ".//button[text()='Выход']")
    PROFILE_DESCRIPTION = (By.XPATH, ".//p[contains(text(), 'персональные данные')]")
    ORDER_HISTORY_BUTTON = (By.XPATH, ".//a[contains(text(), 'История заказов')]")
    