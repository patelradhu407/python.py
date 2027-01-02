# 1. Create a Car class with attributes like brand, model, and speed, and methods to accelerate/brake.

class Car:
    def __init__(self, brand, model, speed):
        self.brand = brand
        self.model = model
        self.speed = speed

    def accelerate(self):
        self.speed += 10
        print("Speed:", self.speed)

    def brake(self):
        self.speed -= 10
        if self.speed < 0:
            self.speed = 0
        print("Speed:", self.speed)


car = Car("BMW", "X5", 50)
car.accelerate()
car.brake()


# 2. Create a BankAccount class with deposit and withdraw methods.

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Balance:", self.balance)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Balance:", self.balance)
        else:
            print("Insufficient Balance")


account = BankAccount(5000)
account.deposit(1000)
account.withdraw(2000)


# 3. Create a Student class with a method to calculate average marks.

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average_marks(self):
        return sum(self.marks) / len(self.marks)


student = Student("Radhika", [80, 90, 85])
print("Average Marks:", student.average_marks())


# 4. Create a Rectangle class with methods to find area and perimeter.

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


rect = Rectangle(10, 5)
print("Area:", rect.area())
print("Perimeter:", rect.perimeter())


# 5. Create an Employee class that displays salary details.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_salary(self):
        print("Employee Name:", self.name)
        print("Salary:", self.salary)


emp = Employee("Radhika", 25000)
emp.display_salary()


# 6. Create a Book class to store title, author, and price, and display details.

class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display_details(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)


book = Book("Python Programming", "John", 500)
book.display_details()


# 7. Create a Circle class to find area and circumference.

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

    def circumference(self):
        return 2 * 3.14 * self.radius


circle = Circle(5)
print("Area:", circle.area())
print("Circumference:", circle.circumference())


# 8. Create a Laptop class with a method to apply discounts on price.

class Laptop:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def apply_discount(self, discount):
        self.price -= self.price * discount / 100
        print("Final Price:", self.price)


laptop = Laptop("Dell", 50000)
laptop.apply_discount(10)


# 9. Create a Flight class with seat booking functionality.

class Flight:
    def __init__(self, flight_name, total_seats):
        self.flight_name = flight_name
        self.total_seats = total_seats
        self.booked_seats = 0

    def book_seat(self):
        if self.booked_seats < self.total_seats:
            self.booked_seats += 1
            print("Seat Booked Successfully")
        else:
            print("No Seats Available")

    def display_seats(self):
        print("Available Seats:", self.total_seats - self.booked_seats)


flight = Flight("Air India", 50)
flight.book_seat()
flight.display_seats()


# 10. Create a Shop class with a method to add and list products.

class Shop:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print("Product Added:", product)

    def list_products(self):
        print("Product List:")
        for product in self.products:
            print(product)


shop = Shop()
shop.add_product("Watch")
shop.add_product("Laptop")
shop.add_product("Mobile")
shop.list_products()