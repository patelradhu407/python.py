# 1. Create a base class Animal and subclasses Dog and Cat.

class Animal:
    def sound(self):
        print("Animal makes sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

dog = Dog()
cat = Cat()

dog.sound()
cat.sound()


# 2. Create a class hierarchy for Vehicle → Car → ElectricCar.

class Vehicle:
    def start(self):
        print("Vehicle started")

class Car(Vehicle):
    def drive(self):
        print("Car is driving")

class ElectricCar(Car):
    def charge(self):
        print("Electric car is charging")

car = ElectricCar()
car.start()
car.drive()
car.charge()


# 3. Implement method overriding in a base and derived class.

class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

animal = Animal()
dog = Dog()

animal.sound()
dog.sound()


# 4. Demonstrate multiple inheritance with two parent classes.

class Father:
    def father_info(self):
        print("Father class")

class Mother:
    def mother_info(self):
        print("Mother class")

class Child(Father, Mother):
    def child_info(self):
        print("Child class")

child = Child()
child.father_info()
child.mother_info()
child.child_info()


# 5. Create a polymorphic function that works with different shapes.

class Circle:
    def area(self):
        return 3.14 * 5 * 5

class Rectangle:
    def area(self):
        return 10 * 5

class Triangle:
    def area(self):
        return 0.5 * 10 * 5

def calculate_area(shape):
    print("Area:", shape.area())

calculate_area(Circle())
calculate_area(Rectangle())
calculate_area(Triangle())


# 6. Create a Bank system with SavingsAccount and CurrentAccount classes.

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def display_balance(self):
        print("Balance:", self.balance)

class SavingsAccount(BankAccount):
    def interest(self):
        print("Savings Account Interest: 5%")

class CurrentAccount(BankAccount):
    def account_type(self):
        print("Current Account")

savings = SavingsAccount(10000)
current = CurrentAccount(20000)

savings.display_balance()
savings.interest()

current.display_balance()
current.account_type()


# 7. Create a class with private attributes and getter/setter methods.

class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks

student = Student("Radhika", 85)

print("Name:", student.get_name())
print("Marks:", student.get_marks())

student.set_name("Suhani")
student.set_marks(90)

print("Updated Name:", student.get_name())
print("Updated Marks:", student.get_marks())


# 8. Create a Teacher and Student class to show inheritance.

class Person:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Name:", self.name)

class Teacher(Person):
    def teach(self):
        print("Teacher is teaching")

class Student(Person):
    def study(self):
        print("Student is studying")

teacher = Teacher("Mr. Patel")
student = Student("Radhika")

teacher.display()
teacher.teach()

student.display()
student.study()


# 9. Create a MusicPlayer class and subclass Spotify to override play method.

class MusicPlayer:
    def play(self):
        print("Playing music")

class Spotify(MusicPlayer):
    def play(self):
        print("Playing music on Spotify")

player = MusicPlayer()
spotify = Spotify()

player.play()
spotify.play()


# 10. Demonstrate the use of super() in inheritance.

class Animal:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Animal Name:", self.name)

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def display(self):
        super().display()
        print("Breed:", self.breed)

dog = Dog("Tommy", "Labrador")
dog.display()