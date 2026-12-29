# =====================================
# PYTHON FUNCTION PROGRAMS
# =====================================

# Q1. Function to check if a number is prime.
print("\nQ1. Prime Number")

def is_prime(num):
    if num <= 1:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True

n = int(input("Enter a number: "))

if is_prime(n):
    print("Prime Number")
else:
    print("Not a Prime Number")


# Q2. Function to reverse a string.
print("\nQ2. Reverse String")

def reverse_string(text):
    return text[::-1]

text = input("Enter a string: ")
print("Reversed String =", reverse_string(text))


# Q3. Function to find factorial.
print("\nQ3. Factorial")

def factorial(num):
    result = 1
    for i in range(1, num + 1):
        result *= i
    return result

n = int(input("Enter a number: "))

if n < 0:
    print("Factorial is not defined for negative numbers")
else:
    print("Factorial =", factorial(n))


# Q4. Function to calculate simple interest.
print("\nQ4. Simple Interest")

def simple_interest(p, r, t):
    return (p * r * t) / 100

p = float(input("Enter Principal Amount: "))
r = float(input("Enter Rate: "))
t = float(input("Enter Time: "))

print("Simple Interest =", simple_interest(p, r, t))


# Q5. Function to check if a word is palindrome.
print("\nQ5. Palindrome")

def is_palindrome(word):
    return word == word[::-1]

word = input("Enter a word: ").lower()

if is_palindrome(word):
    print("Palindrome Word")
else:
    print("Not a Palindrome Word")


# Q6. Function to count vowels in a string.
print("\nQ6. Count Vowels")

def count_vowels(text):
    count = 0
    for ch in text.lower():
        if ch in "aeiou":
            count += 1
    return count

text = input("Enter a string: ")
print("Total Vowels =", count_vowels(text))


# Q7. Function to merge two lists.
print("\nQ7. Merge Two Lists")

def merge_lists(a, b):
    return a + b

list1 = [10, 20, 30]
list2 = [40, 50, 60]

print("Merged List =", merge_lists(list1, list2))


# Q8. Function to find GCD of two numbers.
print("\nQ8. GCD")

def find_gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return abs(a)

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("GCD =", find_gcd(a, b))


# Q9. Function to find area of rectangle.
print("\nQ9. Area of Rectangle")

def rectangle_area(length, width):
    return length * width

length = float(input("Enter length: "))
width = float(input("Enter width: "))

print("Area of Rectangle =", rectangle_area(length, width))


# Q10. Function to check Armstrong number.
print("\nQ10. Armstrong Number")

def is_armstrong(num):
    if num < 0:
        return False

    digits = str(num)
    power = len(digits)
    total = 0

    for digit in digits:
        total += int(digit) ** power

    return total == num

n = int(input("Enter a number: "))

if is_armstrong(n):
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")