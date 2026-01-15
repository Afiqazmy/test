# Module & Libraries

# Module:
# 1. A file containing code (functions, classes, variables, etc.) that can be imported and used in other Python programs.

# Libraries:
# 1. A collection of modules and packages that provide specific functionality.

# Module:
# 1. Create math_utils.py

def add(a, b):
    """Add two numbers"""
    return a + b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

def factorial(n):
    """Calculate factorial of n"""
    if n <= 1:
        return 1
    return n * factorial(n - 1)

PI = 3.14159

class Calculator:
    def __init__(self):
        self.history = []

    def calculate(self, operation, a, b):
        if operation == "add":
            result = add(a, b)
        elif operation == "multiply":
            result = multiply(a, b)
        else:
            result = None

        self.history.append(f"{operation}({a}, {b}) = {result}")
        return result
    
# Module:
# 2. Import functions or class from math_utils.py

from math_utils import add, multiply, factorial, PI, Calculator

result = add(5, 3)
print(f"Addition Result: {result}")

# Libraries:

import os
import sys
import datetime
import random

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))        # Adjust path for imports to root directory

now = datetime.datetime.now()
today = datetime.date.today()
formatted_date = now.strftime("%Y-%m-%d %H:%M:%S")

print(f"Now date: {now}")
print(f"Today's Date: {today}")
print(f"Current Date and Time: {formatted_date}")

random_number = random.randint(1, 100)
random_choice = random.choice(['apple', 'banana', 'orange'])
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)

print(f"Random Number: {random_number}")
print(f"Random Choice: {random_choice}")
print(f"Shuffled List: {numbers}")