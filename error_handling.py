# 1. Function to check if a number is prime

def is_prime(num):
    if num <= 1:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True


print("1. PRIME NUMBER")
n = 7

if is_prime(n):
    print(n, "is a Prime Number")
else:
    print(n, "is Not a Prime Number")


# 2. Function to reverse a string

def reverse_string(text):
    return text[::-1]


print("\n2. REVERSE STRING")
print("Reverse:", reverse_string("Python"))


# 3. Function to find factorial

def factorial(num):
    result = 1

    for i in range(1, num + 1):
        result *= i

    return result


print("\n3. FACTORIAL")
print("Factorial:", factorial(5))


# 4. Function to calculate simple interest

def simple_interest(p, r, t):
    return (p * r * t) / 100


print("\n4. SIMPLE INTEREST")
print("Simple Interest:", simple_interest(1000, 5, 2))


# 5. Function to check palindrome

def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]


print("\n5. PALINDROME")
word = "madam"

if is_palindrome(word):
    print(word, "is a Palindrome")
else:
    print(word, "is Not a Palindrome")


# 6. Function to count vowels in a string


def count_vowels(text):
    count = 0

    for char in text.lower():
        if char in "aeiou":
            count += 1

    return count


print("\n6. COUNT VOWELS")
print("Total Vowels:", count_vowels("Hello Python"))


# 7. Function to merge two lists

def merge_lists(list1, list2):
    return list1 + list2


print("\n7. MERGE TWO LISTS")
a = [1, 2, 3]
b = [4, 5, 6]

print("Merged List:", merge_lists(a, b))


# 8. Function to find GCD of two numbers

def find_gcd(a, b):
    while b:
        a, b = b, a % b

    return abs(a)


print("\n8. GCD OF TWO NUMBERS")
print("GCD:", find_gcd(12, 18))


# 9. Function to find area of rectangle

def rectangle_area(length, width):
    return length * width


print("\n9. AREA OF RECTANGLE")
print("Area:", rectangle_area(10, 5))


# 10. Function to check Armstrong number

def is_armstrong(num):
    if num < 0:
        return False

    digits = str(num)
    power = len(digits)

    total = sum(int(digit) ** power for digit in digits)

    return total == num


print("\n10. ARMSTRONG NUMBER")
n = 153

if is_armstrong(n):
    print(n, "is an Armstrong Number")
else:
    print(n, "is Not an Armstrong Number")

