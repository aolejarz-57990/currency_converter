import requests
import json
from settings import *

class Good:
    def __init__(self, name: str, code: str, rate: float):
        self.name = name
        self.code = code
        self.rate = rate

    def __str__(self):
        return f'{self.code}: {self.name}'


class Currency(Good):
    pass

class Gold(Good):
    def __init__(self, rate):
        super().__init__('Złoto', 'GOLD', rate)

class GoodConverter:
    def __init__(self):
        self.currencies_date = None
        self.gold_date = None
        self.goods = {}

    def fetch_goods(self) -> bool:
        try:
            self.currencies_date, currencies_data = self._fetch_currency_data()
            self.gold_date, gold_price = self._fetch_gold()

            if currencies_data and gold_price:
                gold = Gold(gold_price)

                self.goods = self._parse_currencies(currencies_data) 
                self.goods[gold.code] = gold   

                return True
            
        except Exception as e:
            print(f'Error while fetching data: {str(e)}')

        return False

    def convert_goods(self, input_good: str, volume: float, output_good: str) -> float:
        input_good_rate = self.goods[input_good].rate
        output_good_rate = self.goods[output_good].rate

        output = input_good_rate * volume / output_good_rate
        return round(output, 2)
    
    def is_valid_good(self, code: str) -> bool:
        return code in self.goods
    
    def show_currencies(self) -> str:
        currency_list = ''

        for i, currency in enumerate(self.goods.values()):
            currency_list += f'{i + 1}. {currency} \n'

        return currency_list
    
    def _fetch_gold(self):
        response = requests.get(GOLD_PRICE_URL)

        if response.status_code == 200:
            raw_response = response.text

            response_json = json.loads(raw_response)[0]

            date = response_json.get(GOLD_DATE_FIELD)
            rates = response_json.get(GOLD_PRICE_FIELD)

            if date and rates:
                return date, rates

        return None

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