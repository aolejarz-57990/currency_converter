from currency import CurrencyConverter
from settings import *

INPUT_CODE_ERROR = 'Invalid currency code. Try again.'

def input_currency_code(converter: CurrencyConverter, msg: str, error_msg: str = INPUT_CODE_ERROR) -> str:
    while True:
        code = input(msg)

        if converter.is_valid_currency(code):
           return code
        
        print(error_msg)

def input_currency_volume():
    while True:
        try:
            volume = float(input('Enter volume: '))
        except ValueError:
            print('Entered value is not a number. Try again.')

        if volume <= 0:
            print('Volume must be a positive value. Try again.')
            continue
        
        return volume


if __name__ == '__main__':
    converter = CurrencyConverter()

    if converter.fetch_currencies():
        print(converter.show_currencies())

        input_currency = input_currency_code(converter, 'Enter input currency code: ')
        volume = input_currency_volume()
        output_currency = input_currency_code(converter, 'Enter output currency code: ')

        output_volume = converter.convert_currency(input_currency, volume, output_currency)

        print(f'Output: {output_volume} {output_currency}')