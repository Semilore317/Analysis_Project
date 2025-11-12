# QUESTION 8
#  Write a program that generates random 4 digits number of 0s and 1s and convert the generated number to base 10.

import random
from typing import Tuple

class BinaryConverter:
    def __init__(self, digits: int = 4):
        self.digits = digits
        self.binary_number = ""
        self.decimal_value = 0
    
    def generate_binary(self) -> str:
        # generate a random binary number
        self.binary_number = ''.join(
            random.choice(['0', '1']) for _ in range(self.digits)
        )
        return self.binary_number
    
    def convert_to_decimal(self) -> int:
        # convert binary to decimal
        if not self.binary_number:
            self.generate_binary()
        
        self.decimal_value = int(self.binary_number, 2)
        return self.decimal_value
    
    def generate_and_convert(self) -> Tuple[str, int]:
        binary = self.generate_binary()
        decimal = self.convert_to_decimal()
        return binary, decimal