# Q-1. Print your name, age, and city in one line.

name = "Radhika"
age = 19
city = "Valsad"

print("Q-1 Output:")
print("Name:", name, "Age:", age, "City:", city)


# Q-2. Take user input for two numbers and print their sum.

print("\nQ-2: Sum of Two Numbers")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

total = num1 + num2
print("Sum =", total)


# Q-3. Convert Celsius to Fahrenheit.

print("\nQ-3: Celsius to Fahrenheit")
celsius = float(input("Enter temperature in Celsius: "))

fahrenheit = (celsius * 9/5) + 32
print("Fahrenheit =", fahrenheit)


# Q-4. Store your name and print it in uppercase.

print("\nQ-4: Uppercase Name")
name = "Radhika"

print("Uppercase Name:", name.upper())


# Q-5. Calculate current age from birth year.

print("\nQ-5: Calculate Age")
birth_year = int(input("Enter your birth year: "))

current_year = 2026
age = current_year - birth_year

print("Your Age =", age)


# Q-6. Swap the values of two variables.

print("\nQ-6: Swap Two Numbers")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Before Swapping:", a, b)

a, b = b, a

print("After Swapping:", a, b)


# Q-7. Calculate the area of a rectangle.

print("\nQ-7: Area of Rectangle")
length = float(input("Enter length: "))
width = float(input("Enter width: "))

area = length * width
print("Area =", area)


# Q-8. Check positive or negative number.

print("\nQ-8: Positive or Negative")
num = int(input("Enter a number: "))

if num > 0:
    print("Number is Positive")
elif num < 0:
    print("Number is Negative")
else:
    print("Number is Zero")


# Q-9. Calculate the average of two numbers.

print("\nQ-9: Average of Two Numbers")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

average = (num1 + num2) / 2
print("Average =", average)

print("\nAll 9 Programs Completed Successfully!")