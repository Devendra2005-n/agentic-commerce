
"""
__init__.py
Complete Python Demonstration Project
"""

import os
import sys
import math
import json
import datetime
import random

# -------------------------------
# PACKAGE INITIALIZATION
# -------------------------------

APP_NAME = "Python Mega Project"
VERSION = "1.0.0"
AUTHOR = "Devendra"

print("=" * 60)
print(APP_NAME)
print("Version:", VERSION)
print("Author:", AUTHOR)
print("=" * 60)


# -------------------------------
# BASIC FUNCTIONS
# -------------------------------

def greet(name):
    return f"Hello, {name}! Welcome to Python."


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero!"


# -------------------------------
# CLASS AND OBJECTS
# -------------------------------

class Student:

    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def display(self):
        print("\nStudent Details")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)

    def result(self):
        if self.marks >= 40:
            return "PASS"
        return "FAIL"


# -------------------------------
# INHERITANCE
# -------------------------------

class Person:

    def __init__(self, name):
        self.name = name

    def introduce(self):
        print("My name is", self.name)


class Employee(Person):

    def __init__(self, name, salary):
        super().__init__(name)
        self.salary = salary

    def show_salary(self):
        print("Salary:", self.salary)


# -------------------------------
# LOOP EXAMPLES
# -------------------------------

def loop_examples():

    print("\nFor Loop:")
    for i in range(1, 6):
        print(i)

    print("\nWhile Loop:")
    count = 1

    while count <= 5:
        print(count)
        count += 1


# -------------------------------
# LIST AND DICTIONARY
# -------------------------------

def collection_examples():

    fruits = ["Apple", "Banana", "Mango", "Orange"]

    print("\nFruit List:")
    for fruit in fruits:
        print(fruit)

    student = {
        "name": "Devendra",
        "age": 21,
        "course": "B.Tech",
        "department": "Computer Science"
    }

    print("\nStudent Dictionary:")
    for key, value in student.items():
        print(key, ":", value)


# -------------------------------
# FILE HANDLING
# -------------------------------

def file_handling():

    filename = "sample.txt"

    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write("Welcome to Python Programming!\n")
            file.write("This is a file handling example.")

        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        print("\nFile Content:")
        print(content)

    except IOError as error:
        print("File Error:", error)


# -------------------------------
# JSON HANDLING
# -------------------------------

def json_example():

    data = {
        "name": "Devendra",
        "language": "Python",
        "level": "Beginner"
    }

    json_data = json.dumps(data, indent=4)

    print("\nJSON Data:")
    print(json_data)


# -------------------------------
# MATHEMATICAL OPERATIONS
# -------------------------------

def mathematics():

    number = 25

    print("\nMathematical Operations:")
    print("Square Root:", math.sqrt(number))
    print("Power:", math.pow(5, 2))
    print("Factorial:", math.factorial(5))
    print("Pi:", math.pi)


# -------------------------------
# DATE AND TIME
# -------------------------------

def date_time():

    current = datetime.datetime.now()

    print("\nCurrent Date:", current.date())
    print("Current Time:", current.time())
    print("Year:", current.year)


# -------------------------------
# RANDOM NUMBER GENERATOR
# -------------------------------

def random_example():

    print("\nRandom Number:", random.randint(1, 100))


# -------------------------------
# EXCEPTION HANDLING
# -------------------------------

def exception_example():

    try:
        number = int(input("\nEnter a number: "))
        print("You entered:", number)

    except ValueError:
        print("Please enter a valid integer!")


# -------------------------------
# MENU SYSTEM
# -------------------------------

def main():

    while True:

        print("\n" + "=" * 40)
        print("PYTHON MEGA PROJECT")
        print("=" * 40)

        print("1. Greeting")
        print("2. Calculator")
        print("3. Student Details")
        print("4. Inheritance")
        print("5. Loops")
        print("6. Collections")
        print("7. File Handling")
        print("8. JSON")
        print("9. Mathematics")
        print("10. Date and Time")
        print("11. Random Number")
        print("12. Exception Handling")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            name = input("Enter your name: ")
            print(greet(name))

        elif choice == "2":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            print("Addition:", add(a, b))
            print("Subtraction:", subtract(a, b))
            print("Multiplication:", multiply(a, b))
            print("Division:", divide(a, b))

        elif choice == "3":
            student = Student("Devendra", 21, 85)
            student.display()
            print("Result:", student.result())

        elif choice == "4":
            employee = Employee("Devendra", 30000)
            employee.introduce()
            employee.show_salary()

        elif choice == "5":
            loop_examples()

        elif choice == "6":
            collection_examples()

        elif choice == "7":
            file_handling()

        elif choice == "8":
            json_example()

        elif choice == "9":
            mathematics()

        elif choice == "10":
            date_time()

        elif choice == "11":
            random_example()

        elif choice == "12":
            exception_example()

        elif choice == "0":
            print("Thank you for using Python Mega Project!")
            break

        else:
            print("Invalid choice! Try again.")


# -------------------------------
# PROGRAM ENTRY POINT
# -------------------------------

if __name__ == "__main__":
    main()
