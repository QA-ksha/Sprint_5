from random import randint


class Person:
    USER_NAME = 'semyon_logachev'
    EMAIL = 'semyon_logachev_45_548@yandex.ru'
    PASSWORD = 'Underworld'


class RandomData:
    @staticmethod
    def generate_user_name():
        return f'Тест{randint(1000, 999999)}'

    @staticmethod
    def generate_email():
        return f'test{randint(100000, 999999999)}@yandex.ru'

    @staticmethod
    def generate_password():
        return f'{randint(1000, 9999)}Qwerty'
    