# 1. Custom math module

import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

print("1. Custom Math Module")
print(add(10, 5))
print(subtract(10, 5))
print(multiply(10, 5))
print(divide(10, 5))


# 2. String operations module

def reverse_string(text):
    return text[::-1]

def uppercase(text):
    return text.upper()

def lowercase(text):
    return text.lower()

text = "Hello Python"

print("2. String Operations")
print(reverse_string(text))
print(uppercase(text))
print(lowercase(text))


# 3. Generate 5 random integers

import random

print("3. Random Integers")

for i in range(5):
    print(random.randint(1, 100))


# 4. Display current date and time

from datetime import datetime

print("4. Current Date and Time")
now = datetime.now()

print("Date:", now.date())
print("Time:", now.time())


# 5. Factorial using math module

import math

print("5. Factorial")
num = 5
print(math.factorial(num))


# 6. Circle and Rectangle modules

print("6. Shapes Package")

def circle_area(radius):
    return math.pi * radius * radius

def circle_circumference(radius):
    return 2 * math.pi * radius

def rectangle_area(length, width):
    return length * width

def rectangle_perimeter(length, width):
    return 2 * (length + width)

print("Circle Area:", circle_area(5))
print("Circle Circumference:", circle_circumference(5))
print("Rectangle Area:", rectangle_area(10, 5))
print("Rectangle Perimeter:", rectangle_perimeter(10, 5))


# 7. Import multiple functions and use them

print("7. Multiple Functions")

print("Addition:", add(20, 10))
print("Subtraction:", subtract(20, 10))
print("Multiplication:", multiply(20, 10))


# 8. Shuffle a list

print("8. Shuffle List")

numbers = [1, 2, 3, 4, 5]

random.shuffle(numbers)

print(numbers)


# 9. Difference between two dates

print("9. Date Difference")

from datetime import date

date1 = date(2026, 1, 1)
date2 = date(2026, 12, 31)

difference = abs((date2 - date1).days)

print("Difference:", difference, "Days")


# 10. List files using os module

print("10. List Files")

import os

files = os.listdir(".")

for file in files:
    print(file)