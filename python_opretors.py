
# Q1. Calculate the remainder of two numbers.
print("Q1. Remainder of two numbers")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Remainder =", a % b)


# Q2. Check if a number is even or odd.
print("\nQ2. Even or Odd")
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# Q3. Compare two numbers and print the larger one.
print("\nQ3. Larger Number")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a > b:
    print("Larger number =", a)
elif b > a:
    print("Larger number =", b)
else:
    print("Both numbers are equal")


# Q4. Calculate the square and cube of a number.
print("\nQ4. Square and Cube")
num = int(input("Enter a number: "))
print("Square =", num ** 2)
print("Cube =", num ** 3)


# Q5. Check if two entered numbers are equal.
print("\nQ5. Check Equal Numbers")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a == b:
    print("Both numbers are equal")
else:
    print("Both numbers are not equal")


# Q6. Print True if both numbers are positive, else False.
print("\nQ6. Check Positive Numbers")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print(a > 0 and b > 0)


# Q7. Convert float to integer.
print("\nQ7. Float to Integer")
num = float(input("Enter a decimal number: "))
print("Integer =", int(num))


# Q8. Convert string to int and multiply by 10.
print("\nQ8. String to Integer")
num = input("Enter a number: ")
num = int(num)
print("Result =", num * 10)


# Q9. Use AND and OR operators to check conditions.
print("\nQ9. AND and OR Operators")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("AND Result =", a > 0 and b > 0)
print("OR Result =", a > 0 or b > 0)


# Q10. Print quotient and remainder separately.
print("\nQ10. Quotient and Remainder")
a = int(input("Enter dividend: "))
b = int(input("Enter divisor: "))

if b != 0:
    print("Quotient =", a // b)
    print("Remainder =", a % b)
else:
    print("Division by zero is not allowed")