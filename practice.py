# print("Hello, World!")

# dish_name = "Aaloo paratha"
# print("I love to eat " + dish_name)

# order_quantity = 2
# order_rate = 50.50

# dhaba_items = ["Aaloo paratha", "Paneer paratha", "Gobi paratha", "Methi paratha"]
# print("Dhaba menu: " + str(dhaba_items))

# dhaba_menu = {
#     "Aaloo paratha": 50.50,
#     "Paneer paratha": 60.00,
#     "Gobi paratha": 55.00,
#     "Methi paratha": 45.00  
# }
# print(dhaba_menu)

# print(type(order_quantity))
# print(type(order_rate))

# print(type(str(order_quantity)))


# print("Order quantity: " + str(order_quantity))
# print("Order rate: " + str(order_rate))


# print("Order quantity: ", order_quantity)




# print("-------Billing Section-------")
# order_a_quantity = 2
# order_a_rate = 50.50

# total_a = order_a_quantity * order_a_rate
# print("Total for order A: " + str(total_a))

# order_b_qantity = 5
# order_b_rate = 60.00
# total_b = order_b_qantity * order_b_rate
# print("Total for order B: " + str(total_b))

# total_bill = total_a + total_b
# print("Total bill amount: " + str(total_bill))

# cash_given = 500.00
# change = cash_given - total_bill
# print("Change to be returned: " + str(change))

# budget = 1000.00
# paratha_cost = 39
# max_parathas = (budget // paratha_cost)
# print("Maximum parathas that can be bought with the budget: " + str(max_parathas))

# customer_number = 1234567890
# remainder = customer_number % 100
# print("Remainder when customer number is divided by 100: " + str(remainder))


# base_points = 4
# multiplier = base_points **3
# print("Loyalty points multiplier: " + str(multiplier))


# loyalty_points = 50
# if loyalty_points > 50:
#     print("Customer is eligible for a discount.")
#     discount = loyalty_points * 0.1
#     print("Discount amount: " + str(discount))

#     if discount > 20:
#         print("Customer gets an additional bonus discount of 5.")
#         discount += 5
#         print("Total discount amount: " + str(discount))
#     else:
#         print("Customer does not get an additional bonus discount.")

# elif loyalty_points == 50:
#     print("Customer has exactly 50 loyalty points, eligible for a small discount.")
#     discount = loyalty_points * 0.05
#     print("Discount amount: " + str(discount))

# else:
#     print("Customer is not eligible for a discount.")   



# is_dhaba_open = False
# aaloo_paratha_stock = 10

# if is_dhaba_open:
#     print("Dhaba is open.")
#     if aaloo_paratha_stock > 0:
#         print("Aaloo paratha is available.")
#     else:
#         print("Aaloo paratha is out of stock.")
# else:
#     print("Dhaba is closed.")

list=[1,2,3,4,5,6,7,8,9,10]

for number in list:
    print(number)

for number in range(1,11):
    print(number)

order_queue = {"table_1": "aaloo paratha", "table_2": "gobi paratha", "table_3": "paneer paratha"}
for table, order in order_queue.items():   
    print("Table: " + table + ", Order: " + order)


#.item() whenever we use it on a dictonary it will return a list of tuples where each tuple is a key value pair from the dictionary.
print(order_queue.items())



quantity_aaloo_paratha = 10
while quantity_aaloo_paratha > 0:
    quantity_aaloo_paratha -= 1

    if quantity_aaloo_paratha == 5:
        print("Half of the aaloo parathas are prepared. Time to start preparing gobi parathas.")
        continue
    print("Preparing aaloo paratha. Remaining quantity: " + str(quantity_aaloo_paratha))
    if quantity_aaloo_paratha == 1:
        print("Only one aaloo paratha left. Need to prepare more.")
        break



rows = [1,2,3,4,5]
for row in rows:
    print("Row: " + str(row))
    for seat in range(1, 6):
        print("  Seat: " + str(seat), "row: " + str(row))

print("/n--------Fucntions in Python--------/n")

balance = 1000.00

# function with no parameters and no return value
def check_balance():
    print("Your current balance is: " + str(balance))   


print("Checking balance for the first time:")
check_balance()

# function with parameters and no return value
def update_balance(amount):
    new_balance = balance + amount
    print("Balance updated successfully. New balance: " + str(new_balance))



print("Updating balance by adding 500.00:")

update_balance(500.00)


#function with parameters and return value
def calculate_total_bill(rate, quantity):
    total = rate * quantity
    return total


print("Calculating total bill for Order A:")
total_a = calculate_total_bill(10.00, 5)
print(type(total_a))
print("Total for Order A: " + str(total_a))

#function with default parameter value
def calculate_total_bill_with_tax(rate, quantity, tax_rate=0.05):
    total = rate * quantity
    total_with_tax = total + (total * tax_rate)
    return total_with_tax

class House:
    def __init__(x, color, rooms):
        x.color = color
        x.rooms = rooms

    def describe(x):
        return f"A {x.color} house"
    

my_house = House("blue", 3)
your_house = House("red", 5)

# Each object is unique!
print(my_house.color)    # blue
print(your_house.rooms)  # 5

print(your_house.describe())  # A red house



class Dog:
    def __init__(self, name, breed):
        # 'self' = reference to this object
        self.name = name    # instance attr
        self.breed = breed  # instance attr

    def bark(self):
        return f"{self.name}: Woof!"

rex = Dog("Rex", "Husky")
buddy = Dog("Buddy", "Lab")
print(rex.bark())    # Rex: Woof!
print(buddy.bark())  # Buddy: Woof!


class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # private

    def get_balance(self):       # getter
        return self.__balance

    def deposit(self, amount):   # setter
        if amount > 0:
            self.__balance += amount

acct = BankAccount(1000)
print(acct.get_balance())  # 1000
acct.deposit(500)   
print(acct.get_balance())  # 1500        



class Vehicle:            # Parent class
    def __init__(self, brand):
        self.brand = brand
    def move(self):
        return f"{self.brand} moves"

class Car(Vehicle):       # Car IS-A Vehicle
    def __init__(self, brand, doors):
        super().__init__(brand)   # inherit
        self.doors = doors

car = Car("Toyota", 4)
print(car.move()) # Toyota moves
print(car.doors) # 4




class Animal:
    def sound(self):
        return "..."

class Dog(Animal):
    a = 1

class Cat(Animal):
    def sound(self):      # Override
        return "Meow!"

# One interface — many behaviours
for animal in [Dog(), Cat()]:
    print(animal.sound())

from abc import ABC, abstractmethod

class Shape(ABC):         # Abstract class
    @abstractmethod
    def area(self):       # Contract
        pass              # Must implement!

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14 * self.r ** 2

c = Circle(5)
print(c.area())  

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass

class Car(Vehicle):
    def start_engine(self):
        return "Car engine started"
    
class Bike(Vehicle):
    def start_engine(self):
        return "Bike engine started"
    
toyota = Car()
print(toyota.start_engine())  # Car engine started
honda = Bike()
print(honda.start_engine())   # Bike engine started


# making a class
# class MyClass:
#     className = "MyClass"
#     def sayHello(self, name):
#         print(f"Hello, {name}!, I am {self.className}.")

# obj = MyClass()
# obj.sayHello("Deo") 
# print(type(obj.sayHello("Deo") )) # Hello, Alice!, I am MyClass.

# # class with methods
# class Calculator:
#     def add(self, x, y):
#         return x + y
#     def subtract(self, x, y):
#         return x - y    
#     def multiply(self, x, y):
#         product = x * y
#         return product        
#     def divide(self, x, y):
#         if y != 0:
#             return x / y
#         else:
#             return "Cannot divide by zero"
        
# calc = Calculator()
# print(calc.add(5, 3))       # 8
# print(calc.subtract(5, 3))  # 2
# print(calc.multiply(5, 3))
# print(type(calc.multiply(5, 3)))  # 15
# print(calc.divide(5, 3))    # 1.6666666666666667
# print(calc.divide(5, 0))    # Cannot divide by zero


class Student:
    def __init__(self, name, grade, admissionNumber):
        self.name = name
        self.grade = grade
        self.admissionNumber = admissionNumber

    def is_passing(self):
        return self.grade >= 60
    
    def details(self):
        return f"{self.name} (Admission Number: {self.admissionNumber}) has a grade of {self.grade}"
    
student1 = Student("Ronit", 0, "2021BTCS106")
student2 = Student("Alice", 85, "2021BTCS107")  
print(student1.is_passing())  # False
print(student2.is_passing())  # True

print(student1.details())  # Ronit (Admission Number: 2021BTCS106) has a grade of 0
print(student2.details())  # Alice (Admission Number: 2021BTCS107)


# class encapsulationDemo:
#     def __init__(self, value):
#         self.__private_value = value  # private attribute

#     def get_value(self):  # getter method
#         return self.__private_value

#     def set_value(self, new_value):  # setter method
#         if new_value >= 0:
#             self.__private_value = new_value

# demo = encapsulationDemo(10)
# print(demo.get_value())  # 10
# demo.set_value(20)
# print(demo.get_value())  # 20


# class areaCalulator:
#     def areaOfCircle(self, r):
#         area=  3.14 * r ** 2
#         return area
#     def areaOfRectangle(self, l, b):
#         area = l * b
#         return area
    

# calc = areaCalulator()
# print(calc.areaOfCircle(5))  # 78.5


# class shapes:
#     def area (self, l, b):
#         return l * b
    
# # class rectangle(shapes):
# #     def area(self, l, b):
# #         return (l*b)  # Call parent method

# class square(shapes):
#     def area(self, s):
#         return s ** 2

# class circle(shapes):
#     def area(self, r):
#         return 3.14 * r ** 2
    
# squ = square()
# print(squ.area(4))  # 16
# circ = circle()     
# print(circ.area(5))  # 78.5
