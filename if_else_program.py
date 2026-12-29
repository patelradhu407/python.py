# =====================================
# PYTHON IF-ELSE PROGRAMS
# =====================================

# Q1. Check if a person is eligible to vote (age >= 18).
print("\nQ1. Voting Eligibility")
age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")


# Q2. Grade calculator based on marks.
# 90+ = A, 80+ = B, else C.
print("\nQ2. Grade Calculator")
marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
else:
    print("Grade C")


# Q3. Simulate a traffic light.
print("\nQ3. Traffic Light")
light = input("Enter traffic light color: ").lower()

if light == "red":
    print("Stop")
elif light == "yellow":
    print("Wait")
elif light == "green":
    print("Go")
else:
    print("Invalid Color")


# Q4. ATM withdrawal check.
print("\nQ4. ATM Withdrawal")
balance = float(input("Enter your balance: "))
amount = float(input("Enter withdrawal amount: "))

if amount > 0 and amount <= balance:
    print("Withdrawal Successful")
    print("Remaining Balance =", balance - amount)
else:
    print("Insufficient Balance or Invalid Amount")


# Q5. Check if a number is positive, negative, or zero.
print("\nQ5. Positive Negative or Zero")
num = int(input("Enter a number: "))

if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")


# Q6. Check if a number lies within a given range.
print("\nQ6. Number in Range")
num = int(input("Enter a number: "))
start = int(input("Enter starting range: "))
end = int(input("Enter ending range: "))

if start <= num <= end:
    print("Number is within range")
else:
    print("Number is outside range")


# Q7. Username and password verification.
print("\nQ7. Login Verification")
username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "12345":
    print("Login Successful")
else:
    print("Invalid Username or Password")


# Q8. Electricity bill calculator based on units consumed.
print("\nQ8. Electricity Bill")
units = float(input("Enter electricity units: "))

if units < 0:
    print("Invalid Units")
elif units <= 100:
    bill = units * 3
    print("Electricity Bill =", bill)
elif units <= 200:
    bill = (100 * 3) + (units - 100) * 5
    print("Electricity Bill =", bill)
else:
    bill = (100 * 3) + (100 * 5) + (units - 200) * 7
    print("Electricity Bill =", bill)


# Q9. Simple calculator.
print("\nQ9. Simple Calculator")
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    print("Addition =", a + b)
elif operator == "-":
    print("Subtraction =", a - b)
elif operator == "*":
    print("Multiplication =", a * b)
elif operator == "/":
    if b != 0:
        print("Division =", a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid Operator")


# Q10. Check type of triangle.
print("\nQ10. Triangle Type")
a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))

if a <= 0 or b <= 0 or c <= 0:
    print("Invalid Triangle")
elif a + b <= c or a + c <= b or b + c <= a:
    print("Invalid Triangle")
elif a == b == c:
    print("Equilateral Triangle")
elif a == b or b == c or a == c:
    print("Isosceles Triangle")
else:
    print("Scalene Triangle")