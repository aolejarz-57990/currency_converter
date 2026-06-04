from currency import GoodConverter
from settings import *

INPUT_CODE_ERROR = 'Invalid currency code. Try again.'

def input_good_code(converter: GoodConverter, msg: str, error_msg: str = INPUT_CODE_ERROR) -> str:
    while True:
        code = input(msg)

        if converter.is_valid_good(code):
           return code
        
        print(error_msg)

def input_volume():
    while True:
        try:
            volume = float(input('Enter volume: '))
        except ValueError:
            print('Entered value is not a number. Try again.')
            continue

        if volume <= 0:
            print('Volume must be a positive value. Try again.')
            continue
        
        return volume


if __name__ == '__main__':
    converter = GoodConverter()

    if converter.fetch_goods():
        print(converter.show_currencies())

        input_good = input_good_code(converter, 'Enter input good code: ')
        volume = input_volume()
        output_good = input_good_code(converter, 'Enter output good code: ')

        output_volume = converter.convert_goods(input_good, volume, output_good)

        print(f'Output: {output_volume} {output_good}')