# 1. Print numbers from 1 to 10.

for i in range(1, 11):
    print(i)


# 2. Display multiplication table for a given number.

num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# 3. Find factorial of a number.

num = int(input("Enter a number: "))
factorial = 1

for i in range(1, num + 1):
    factorial *= i

print("Factorial:", factorial)


# 4. Generate the first N Fibonacci numbers.

n = int(input("Enter number of terms: "))

a = 0
b = 1

for i in range(n):
    print(a)
    a, b = b, a + b


# 5. Check if a number is prime.

num = int(input("Enter a number: "))

if num <= 1:
    print("Not a Prime Number")
else:
    for i in range(2, num):
        if num % i == 0:
            print("Not a Prime Number")
            break
    else:
        print("Prime Number")


# 6. Reverse a number.

num = int(input("Enter a number: "))
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reverse Number:", reverse)


# 7. Count digits in a number.

num = int(input("Enter a number: "))
num = abs(num)

count = 0

if num == 0:
    count = 1
else:
    while num > 0:
        count += 1
        num //= 10

print("Total Digits:", count)


# 8. Find sum of even numbers between 1–100.

total = 0

for i in range(1, 101):
    if i % 2 == 0:
        total += i

print("Sum of Even Numbers:", total)


# 9. Print a pyramid pattern.

rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):
    print(" " * (rows - i) + "* " * i)


# 10. Find all divisors of a number.

num = int(input("Enter a number: "))

print("Divisors are:")

for i in range(1, abs(num) + 1):
    if num % i == 0:
        print(i)