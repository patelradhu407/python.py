# 1. Write a program to handle division by zero error.

try:
    a = 10
    b = 0
    result = a / b
    print(result)

except ZeroDivisionError:
    print("Cannot divide by zero")


# 2. Write a program to handle invalid integer input.

try:
    num = int(input("Enter an integer: "))
    print("Number:", num)

except ValueError:
    print("Invalid integer input")


# 3. Write a program to open a file and handle the file not found error.

try:
    file = open("data.txt", "r")
    print(file.read())
    file.close()

except FileNotFoundError:
    print("File not found")


# 4. Write a program to demonstrate multiple exception blocks.

try:
    num = int(input("Enter a number: "))
    result = 100 / num
    print("Result:", result)

except ValueError:
    print("Please enter a valid number")

except ZeroDivisionError:
    print("Cannot divide by zero")

except Exception as e:
    print("Error:", e)


# 5. Write a program to use finally for resource cleanup.

try:
    file = open("sample.txt", "r")
    print(file.read())

except FileNotFoundError:
    print("File not found")

finally:
    print("Resource cleanup completed")


# 6. Write a program to create a custom exception for invalid age (<18).

class InvalidAgeError(Exception):
    pass

try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise InvalidAgeError("Age must be 18 or above")

    print("Valid age")

except InvalidAgeError as e:
    print(e)

except ValueError:
    print("Enter a valid age")


# 7. Write a program to handle IndexError when accessing a list.

try:
    numbers = [10, 20, 30, 40]

    index = int(input("Enter index: "))

    print("Element:", numbers[index])

except IndexError:
    print("Index out of range")

except ValueError:
    print("Enter a valid integer")


# 8. Write a program that takes two numbers and handles all possible errors.

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b

    print("Division:", result)

except ValueError:
    print("Invalid input")

except ZeroDivisionError:
    print("Cannot divide by zero")

except Exception as e:
    print("Error:", e)


# 9. Write a program to log errors to a file instead of printing them.

import logging

logging.basicConfig(
    filename="error.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    a = 10
    b = 0
    result = a / b

except Exception as e:
    logging.error("Error occurred: %s", e)


# 10. Write a program that validates an email format and raises an exception for invalid ones.

import re

class InvalidEmailError(Exception):
    pass

try:
    email = input("Enter email address: ")

    pattern = r'^[\w\.-]+@[\w\.-]+\.[a-zA-Z]{2,}$'

    if not re.match(pattern, email):
        raise InvalidEmailError("Invalid email format")

    print("Valid email address")

except InvalidEmailError as e:
    print(e)