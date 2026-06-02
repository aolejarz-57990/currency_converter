import requests
import json
from settings import *

class Currency:
    def __init__(self, name: str, code: str, rate: float):
        self.name = name
        self.code = code
        self.rate = rate

    def __str__(self):
        return f'{self.code}: {self.name}'

class CurrencyConverter:
    def __init__(self):
        self.date = None
        self.currencies = {}

    def fetch_currencies(self) -> bool:
        try:
            self.date, currencies_data = self._fetch_currency_data()

            if currencies_data:
                self.currencies = self._parse_currencies(currencies_data)
                return True
            
        except Exception as e:
            print(f'Error while fetching data: {str(e)}')

        return False

    def convert_currency(self, input_currency: str, volume: float, output_currency: str) -> float:
        input_currency_rate = self.currencies[input_currency].rate
        output_currency_rate = self.currencies[output_currency].rate

        output = input_currency_rate * volume / output_currency_rate
        return round(output, 2)
    
    def is_valid_currency(self, code: str) -> bool:
        return code in self.currencies
    
    def show_currencies(self) -> str:
        currency_list = ''

        for i, currency in enumerate(self.currencies.values()):
            currency_list += f'{i + 1}. {currency} \n'

        return currency_list

    def _fetch_currency_data(self):
        response = requests.get(CURRENCY_RATES_URL)

        if response.status_code == 200:
            raw_response = response.text

            response_json = json.loads(raw_response)[0]

            date = response_json.get(DATE_FIELD)
            rates = response_json.get(RATES_FIELD)

            if date and rates:
                return date, rates

        return None
    
    def _parse_currencies(self, rates_data: list[dict]) -> dict[str, Currency]:
        currencies = {}
        for currency_data in rates_data:
            name = currency_data[NAME_FIELD]
            code = currency_data[CODE_FIELD]
            rate = currency_data[RATE_FIELD]

            currencies[code] = Currency(name, code, rate)

        currencies['PLN'] = Currency('polski złoty', 'PLN', 1)

        return currencies
    