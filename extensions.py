import json

import requests


class APIException(Exception):
    """Исключение для ошибок, возникающих при работе с ботом"""
    pass


class CurrencyConverter:
    """Класс для конвертации валют"""

    CURRENCIES = {
        "евро": "EUR",
        "доллар": "USD",
        "рубль": "RUB",
        "белрубль": "BYN",
        "юань": "CNY",
    }

    @staticmethod
    def _normalize_currency(currency_name):
        """Приводит название валюты к единому виду"""
        return currency_name.strip().lower()

    @staticmethod
    def _get_ticker(currency_name):
        """Возвращает код выбранной валюты"""

        try:
            return CurrencyConverter.CURRENCIES[currency_name]
        except KeyError:
            raise APIException(
                f"Валюта '{currency_name}' не поддерживается"
            )

    @staticmethod
    def get_price(base, quote, amount):
        """Возвращает стоимость указанного количества одной валюты в другой"""

        base = CurrencyConverter._normalize_currency(base)
        quote = CurrencyConverter._normalize_currency(quote)

        if base == quote:
            raise APIException(
                "Нельзя конвертировать одинаковые валюты"
            )

        base_ticker = CurrencyConverter._get_ticker(base)
        quote_ticker = CurrencyConverter._get_ticker(quote)

        try:
            amount = float(amount)
        except ValueError:
            raise APIException(
                "Количество должно быть числом"
            )

        if amount <= 0:
            raise APIException(
                "Количество должно быть больше нуля"
            )

        url = f"https://api.exchangerate-api.com/v4/latest/{base_ticker}"

        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            raise APIException(
                "Не удалось получить данные о курсах валют"
            )

        response_data = json.loads(response.text)

        exchange_rate = response_data["rates"][quote_ticker]

        converted_amount = amount * exchange_rate

        return round(converted_amount, 2)