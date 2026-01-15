# Functions

# Reusable block of code that do specific task

# Example:
# Function with parameters
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Alice")

# Functions with return values
def add_numbers(a, b):
    return a + b

result = add_numbers(5, 3)
print(result)      # 8

# Default parameters
def greet_with_title(name, title="Mr."):
    return f"Hello, {title} {name}!"

print(greet_with_title("Smith"))            # "Hello, Mr. Smith!"
print(greet_with_title("Johnson","Dr."))    # "Hello, Dr. Johnson!" 

# 1. args: (Argument)
# access by index: args[0]
# unpacking: func(*list)
# Example 1:
# *args - variable number of arguments
def sum_all(*args):
    return sum(args)

print(sum_all(1, 2, 3, 4, 5))           # 15

# 2. kwargs: (Keyword arguments)
# access by key: kwargs['key']
# unpacking: func(**dict)
# Example 2:
# **kwargs - keyword arguments
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=25, city="New York")

# 3. args & kwargs:
# Combining *args and **kwargs
# Example 3:
def flexible_function(*args, **kwargs):
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)

flexible_function(1, 2, 3, name="Alice", age=25)

# 4. Lambda functions (anonymous functions)
square = lambda x: x**2
print(square(5))        # 25

add = lambda x, y: x + y
print(add(3, 4))        # 7

# Exercises:
# 1. Write a function that check if a number is prime.
# Zarul code:
def is_prime(num):
    if num <= 1:
        return (f"{num} is not a prime number.")
    elif num == 2:
         return (f"{num} is a prime number.")
    elif num % 2 == 0:
         return (f"{num} is not a prime number.")


try:
    num = int(input("Enter a number to check if it's prime: "))
    if is_prime(num):
        print(f"{num} is a prime number.")
    else:
        print(f"{num} is not a prime number.")
except ValueError:
    print("Input is not a number.")

# Aqeel code:
while True:
    try:
        input_number = int(input("Please enter a number to check if it is prime: "))
        if input_number <= 1:
            print("Please enter an integer greater than 1.")
        else:
            break
    except ValueError:
        print("Please enter a valid integer")

def is_prime(n):
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print(is_prime(input_number))


# 2. Build a temperature converter function. (Celcius to Fahrenheit)
