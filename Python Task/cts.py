# %%
print("Hello World!")  #first

# %%
#ex4
def calculate_salary(salary,tax_rate):
    net_salary=salary-(salary*tax_rate)
    return net_salary

salary = 75000.5
tax_rate = 0.18

result = calculate_salary(salary,tax_rate)
print(f"Net Salary:{result:.2f}")

# %%
#ex5
def display_coordinates(coords):
    if len(coords) != 2:
        print("Invalid Coordinates")
        return

    x, y = coords
    print(f"X = {x}, Y = {y}")

display_coordinates((10, 20))

# %%
#ex6
def odd_or_even(number):
    return "even" if number%2==0 else "odd"

number = 17
print(odd_or_even(number))

# %%
#ex7
def split_bill(total_bill,people):
    if total_bill<=0 or people<=0:
        return "individual input"
    return total_bill//people

total_bill = 1250
people = 4

print("individual share:",split_bill(total_bill,people))

# %%
#ex8
def salary_stats(salaries):
    if not salaries:
        return "empty list7"
    print("lowest salary:",min(salaries))
    print("highest salary:",max(salaries))

salary_list=[50000,75000,62000,95000]

salary_stats(salary_list)

# %%
#ex9
def greet_user():
    name=input("enter your name:").strip()

    if not name:
        print("Name cannot be empty")
        return 

    print(f"hello,{name}!")

greet_user()

# %%
#ex10
def next_year_age():
    age = input("Enter your age: ")

    if not age.isdigit():
        print("Invalid Age")
        return

    age = int(age)
    print(f"Next year you'll be {age + 1}")

next_year_age()

# %%
#ex11
def weight_conversion():

    kg=float(input("enter weight in kg: ")) #kg=60
    
    lbs = kg * 2.20462
    print(f"weight in pounds:{lbs:.2f}")

weight_conversion()



# %%
#ex12
def check_pass(marks):
    if marks>=100 and marks<=0:
        return "invalid input"
    if marks>=50:
        print("pass")

    else:
        print("fail")

marks=75
check_pass(marks)

# %%
#ex13
def even_or_odd(num):
    
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")

num = 8
even_or_odd(num)

# %%
#ex14
def assign_grade(score):
    
    if score >= 80:
        grade = "A"
    elif score >= 60:
        grade = "B"
    else:
        grade = "C"

    print(f"Score: {score}")
    print(f"Grade: {grade}")

score = 88
assign_grade(score)

# %%
#ex15
def login(user, pwd):
    
    if user == "admin":
        if pwd == "pass123":
            print("Login Successful")
        else:
            print("Wrong Password")
    else:
        print("Invalid User")

user = "admin"
pwd = "pass123"

login(user, pwd)

# %%
#ex16
def print_numbers(count):

    for i in range(count):
        print(i+1)

print_numbers(5)

# %%
#ex17
def print_numbers(count):

    while count>0:
        print(count)
        count-=1

print_numbers(5)

# %%
#ex18
def first_even(start,end):
    for i in range(start,end+1):
        if i%2==0:
            print("first even number:",i)
            break

first_even(3,15)

# %%
#ex19
def sum_odds():
    total = 0

    for i in range(10):
        if i % 2 == 0:
            continue

        total += i

    print("sum of odd numbers:", total)

sum_odds()

# %%
#ex20
def placeholder():
    pass

placeholder()

print("Function defined")

# %%
#ex21
def check_nested():
    condition1 = True
    condition2 = True

    if condition1:
        if condition2:
            print("Nested")

    print("Indentation is correct")

check_nested()

# %%
#ex22
def calculate_salary():
    # base salary of employee
    base_salary = 50000

    # bonus amount
    bonus = 10000

    # calculate total salary
    total_salary = base_salary + bonus

    print("Total Salary:", total_salary)

calculate_salary()

# %%
#ex23
import math

def circle_area(radius):

    area = math.pi * radius ** 2
    print(f"Area of Circle: {area:.2f}")

circle_area(5)

# %%
#ex24
from math import *

def math_demo(number):
    if number < 0:
        print("invalid number")
        return

    print("square Root:", sqrt(number))
    print("power:", pow(number, 2))
    print("pi:", pi)

math_demo(16)

# %%
#ex25
def add(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        return "Invalid Input"

    return a + b

result = add(5, 3)
print("Sum:", result)

# %%
#ex26
def rectangle_area(length, width):
    if length <= 0 or width <= 0:
        return "invalid input"

    return length * width

print("Area:", rectangle_area(5, 3))

# %%
#ex27
def string_length(text):
    if not text:
        print("Empty String")
        return

    print("length:", len(text))

string_length("Python Programming")

# %%
#ex28
def write_file():
    with open("greeting.txt", "w") as file:
        file.write("Hello World")

    print("Data written successfully")

write_file()

# %%
#ex29
def read_file():
    try:
        with open("greeting.txt", "r") as file:
            content = file.read()

        print(content)

    except FileNotFoundError:
        print("File not found")

read_file()

# %%
#ex30
def divide(a, b):
    try:
        result = a / b
        print("Result:", result)

    except ZeroDivisionError:
        print("Error: Cannot divide by zero")

divide(10, 2)
divide(10, 0)

# %%
#ex31
def display_cart():
    cart = [100, 250, 75]

    if not cart:
        print("Cart is empty")
        return

    print("Shopping Cart:", cart)

display_cart()

# %%
#ex32
def add_expense(expenses, amount):
    if amount <= 0:
        print("Invalid Expense Amount")
        return

    expenses.append(amount)
    print("Updated Expenses:", expenses)

expenses = [500, 1200, 800]
add_expense(expenses, 650)

# %%
#ex33
def merge_employee_data(emp1, emp2):
    if not isinstance(emp1, dict) or not isinstance(emp2, dict):
        print("Invalid Dictionary Input")
        return

    emp1.update(emp2)
    print("Updated Employee Data:")
    print(emp1)

employee1 = {"name": "John", "salary": 50000}
employee2 = {"department": "IT"}

merge_employee_data(employee1, employee2)

# %%
#ex34
def get_salary(data, department, employee):
    if department not in data:
        print("Department not found")
        return

    if employee not in data[department]:
        print("Employee not found")
        return

    print(f"{employee}'s Salary:", data[department][employee])

employees = {
    "IT": {
        "John": 60000,
        "David": 75000
    },
    "HR": {
        "Mary": 55000
    }
}

get_salary(employees, "IT", "David")

# %%
#ex35
def display_coordinates(coords):
    if len(coords) != 2:
        print("Invalid Coordinates")
        return

    print(f"X Coordinate: {coords[0]}")
    print(f"Y Coordinate: {coords[1]}")

coordinates = (15, 25)

display_coordinates(coordinates)

# %%
#ex36
def common_skills(set1, set2):
    if not isinstance(set1, set) or not isinstance(set2, set):
        print("Invalid Input")
        return

    common = set1 & set2
    print("Common Skills:", common)

skills1 = {"Python", "Java", "SQL", "AWS"}
skills2 = {"Python", "C++", "AWS", "HTML"}

common_skills(skills1, skills2)

# %%
#ex37
class Employee:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Employee Name:", self.name)

emp1 = Employee("John")
emp2 = Employee("David")
emp3 = Employee("Mary")

emp1.display()
emp2.display()
emp3.display()

# %%
#ex38
class Employee:
    def __init__(self, name):
        self.name = name
        self.salary = 0

    def set_salary(self, salary):
        if salary > 0:
            self.salary = salary
        return self

    def apply_raise(self, percentage):
        if percentage > 0:
            self.salary += self.salary * (percentage / 100)
        return self

    def display(self):
        print(f"Employee: {self.name}")
        print(f"Final Salary: {self.salary:.2f}")
        return self

emp = Employee("John")
emp.set_salary(50000).apply_raise(10).display()

# %%
#ex39
class Employee:
    def work(self):
        print("Employee is working")

class Developer(Employee):
    def work(self):
        print("Developer writes code")

class Manager(Employee):
    def work(self):
        print("Manager manages team")

employees = [Developer(), Manager()]

for emp in employees:
    emp.work()

# %%
#ex40
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @classmethod
    def from_string(cls, data):
        name, salary = data.split(",")
        return cls(name, int(salary))

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)

emp = Employee.from_string("Shubh,75000")
emp.display()

# %%
#ex41
import json

class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def __str__(self):
        return f"ID:{self.emp_id}, Name:{self.name}, Salary:{self.salary}"

employees = {
    "101": Employee("101", "John", 50000),
    "102": Employee("102", "David", 65000)
}

data = {
    emp_id: {
        "name": emp.name,
        "salary": emp.salary
    }
    for emp_id, emp in employees.items()
}

with open("emps.json", "w") as file:
    json.dump(data, file, indent=4)

with open("emps.json", "r") as file:
    loaded = json.load(file)

for emp_id, details in loaded.items():
    print(emp_id, details)

# %%
#ex42
import statistics

try:
    with open("sales.txt", "r") as file:
        sales = [float(line.strip()) for line in file]

    print("Mean:", statistics.mean(sales))
    print("Median:", statistics.median(sales))

except FileNotFoundError:
    print("sales.txt not found")

except ValueError:
    print("Invalid data in file")

# %%
#ex43
import statistics

try:
    with open("sales.txt", "r") as file:
        sales = [float(line.strip()) for line in file]

    print("Mean:", statistics.mean(sales))
    print("Median:", statistics.median(sales))

except FileNotFoundError:
    print("sales.txt not found")

except ValueError:
    print("Invalid data in file")

# %%
#ex44
import csv

employees = []

with open("employees.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["SALARY"] = int(row["SALARY"])
        employees.append(row)

high_salary = [emp for emp in employees if emp["SALARY"] > 50000]

avg_salary = sum(emp["SALARY"] for emp in employees) / len(employees)

print("Employees > 50000")
print(high_salary)

print("Average Salary:", avg_salary)

# %%
import csv

def analyze_expenses():
    expenses = {}

    try:
        with open("expense_data.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                category = row["Category"]
                amount = float(row["Amount"])

                expenses[category] = expenses.get(category, 0) + amount

        print("Expense Summary")
        print("-" * 25)

        for category, total in expenses.items():
            print(f"{category}: ₹{total:.2f}")

    except FileNotFoundError:
        print("expense_data.csv not found")

analyze_expenses()

# %%
import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=13.08&longitude=80.27&current_weather=true"

try:
    response = requests.get(url)
    data = response.json()

    print("Temperature:", data["current_weather"]["temperature"], "°C")
    print("Weather Code:", data["current_weather"]["weathercode"])

except requests.exceptions.RequestException as e:
    print("Network Error:", e)

# %%
#ex47
def calculate(a, b, op):
    try:
        if op == "+":
            return a + b
        elif op == "-":
            return a - b
        elif op == "*":
            return a * b
        elif op == "/":
            return a / b
        else:
            return "Invalid Operator"

    except ZeroDivisionError:
        return "Cannot divide by zero"

try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    op = input("Enter operator (+,-,*,/): ")

    print("Result:", calculate(a, b, op))

except ValueError:
    print("Invalid Number")

# %%
#ex48
class CartItem:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def calculate_total(self):
        return sum(item.price * item.quantity for item in self.items)

cart = ShoppingCart()

cart.add_item(CartItem("Laptop", 50000, 1))
cart.add_item(CartItem("Mouse", 500, 2))

subtotal = cart.calculate_total()
gst = subtotal * 0.18

print("Subtotal:", subtotal)
print("GST:", gst)
print("Total:", subtotal + gst)

# %%
#ex49
from tabulate import tabulate

class Converter:
    def c_to_f(self, c):
        return (c * 9/5) + 32

    def c_to_k(self, c):
        return c + 273.15

c = float(input("Enter Celsius: ")) #30

data = [
    ["Fahrenheit", f"{Converter().c_to_f(c):.2f}"],
    ["Kelvin", f"{Converter().c_to_k(c):.2f}"]
]

print(tabulate(data, headers=["Unit", "Value"]))

# %%
#ex50
import shutil

copied = set()

try:
    source = "sample.txt"

    if source not in copied:
        shutil.copy(source, "backup")
        copied.add(source)

        with open("backup.log", "a") as log:
            log.write(f"Copied {source}\n")

except FileNotFoundError:
    print("File Not Found")

except PermissionError:
    print("Permission Denied")

# %%
#ex51
import hashlib

class URLShortener:
    def __init__(self):
        self.urls = {}

    def shorten(self, url):
        short = hashlib.md5(url.encode()).hexdigest()[:6]
        self.urls[short] = url
        return short

    def retrieve(self, code):
        return self.urls.get(code)

shortener = URLShortener()

code = shortener.shorten("https://www.google.com")

print("Short URL:", code)
print("Original URL:", shortener.retrieve(code))

# %%
#ex52
import json

students = {}

def add_grade(student, grade):
    if not (0 <= grade <= 100):
        return

    students.setdefault(student, []).append(grade)

def gpa(student):
    return sum(students[student]) / len(students[student])

add_grade("John", 80)
add_grade("John", 90)

print("GPA:", gpa("John"))

with open("grades.json", "w") as file:
    json.dump(students, file)

# %%
#ex53
from datetime import datetime

class Task:
    def __init__(self, name, due_date, priority):
        self.name = name
        self.due_date = datetime.strptime(due_date, "%Y-%m-%d")
        self.priority = priority

tasks = [
    Task("Project", "2026-06-15", 1),
    Task("Assignment", "2026-06-05", 2)
]

tasks.sort(key=lambda x: x.due_date)

today = datetime.now()

for task in tasks:
    print(task.name, task.due_date.date())

print("\nOverdue Tasks:")

for task in tasks:
    if task.due_date < today:
        print(task.name)

# %%
#ex54
class Product:
    def __init__(self, name):
        self.name = name

class Perishable(Product):
    pass

class Electronics(Product):
    pass

inventory = {
    "Milk": 3,
    "Laptop": 20,
    "Bread": 2
}

low_stock = {item for item, qty in inventory.items() if qty < 5}

print("Inventory:")

for item, qty in inventory.items():
    print(item, qty)

print("Low Stock Alerts:", low_stock)

# %%
#ex55
import matplotlib.pyplot as plt

class Category:
    def __init__(self, name, limit):
        self.name = name
        self.limit = limit
        self.spent = 0

    def add_expense(self, amount):
        self.spent += amount

        if self.spent > self.limit:
            print(f"{self.name} exceeded budget!")

food = Category("Food", 5000)
travel = Category("Travel", 3000)

food.add_expense(4500)
food.add_expense(1000)

travel.add_expense(2000)

labels = ["Food", "Travel"]
amounts = [food.spent, travel.spent]

plt.pie(amounts, labels=labels, autopct="%1.1f%%")
plt.title("Monthly Budget")
plt.show()


