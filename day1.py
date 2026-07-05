def calculate_score(screen_time, social_media, sleep, exercise, pickups):

    score = 100

    if screen_time > 8:
        score -= 25
    elif screen_time > 6:
        score -= 15

    if social_media > 4:
        score -= 20
    elif social_media > 2:
        score -= 10

    if sleep < 7:
        score -= 20

    if exercise < 30:
        score -= 15

    if pickups > 80:
        score -= 20
    elif pickups > 50:
        score -= 10

    return score


def get_status(score):
    if score >= 80:
        return "Excellent Digital Balance"
    elif score >= 60:
        return "Moderate Usage"
    elif score >= 40:
        return "Needs Improvement"
    else:
        return "Digital Overload Risk"


def show_recommendations(screen_time, sleep, exercise):

    print("\nRecommendations")

    if screen_time > 6:
        print("- Reduce non-essential screen time.")

    if sleep < 7:
        print("- Aim for at least 7-8 hours of sleep.")

    if exercise < 30:
        print("- Include at least 30 minutes of physical activity.")

    if screen_time <= 6 and sleep >= 7 and exercise >= 30:
        print("- Great balance. Maintain your routine.")


print("=" * 50)
print("      DIGITAL WELLBEING CHECKER")
print("=" * 50)

name = input("Enter your name: ")

while True:

    print("\nEnter your daily statistics\n")

    screen_time = float(input("Total Screen Time (hours): "))
    social_media = float(input("Social Media Usage (hours): "))
    sleep = float(input("Sleep Duration (hours): "))
    exercise = int(input("Exercise Time (minutes): "))
    pickups = int(input("Phone Pickups Per Day: "))

    valid = True

    for value in [screen_time, social_media, sleep]:
        if value < 0:
            valid = False

    if exercise < 0 or pickups < 0:
        valid = False

    if valid:
        break

    print("\nPlease enter valid positive values.\n")

score = calculate_score(
    screen_time,
    social_media,
    sleep,
    exercise,
    pickups
)

status = get_status(score)

print("\n" + "=" * 50)
print("         DIGITAL WELLBEING REPORT")
print("=" * 50)

print("User:", name)
print("Wellbeing Score:", score, "/ 100")
print("Status:", status)

print("\nLifestyle Analysis")

if screen_time > 8:
    print("- High daily screen exposure detected.")

if social_media > 4:
    print("- Social media usage is above recommended levels.")

if sleep < 7:
    print("- Sleep duration is below healthy standards.")

if exercise >= 30:
    print("- Healthy physical activity maintained.")

show_recommendations(
    screen_time,
    sleep,
    exercise
)

print("\nThank you for using Digital Wellbeing Checker.")




name = "sahil"
age = 18
height = 5.8




dish_name = "Aaloo paratha"
print("I love to eat " + dish_name)

order_quantity = 2
order_rate = 50.50

dhaba_items = ["Aaloo paratha", "Paneer paratha", "Gobi paratha", "Methi paratha"]
print("Dhaba menu: " + str(dhaba_items))

dhaba_menu = {
    "Aaloo paratha": 50.50,
    "Paneer paratha": 60.00,
    "Gobi paratha": 55.00,
    "Methi paratha": 45.00  
}
print(dhaba_menu)

print(type(order_quantity))
print(type(order_rate))

print(type(str(order_quantity)))


print("Order quantity: " + str(order_quantity))
print("Order rate: " + str(order_rate))


print("Order quantity: ", order_quantity)




print("-------Billing Section-------")
order_a_quantity = 2
order_a_rate = 50.50

total_a = order_a_quantity * order_a_rate
print("Total for order A: " + str(total_a))

order_b_qantity = 5
order_b_rate = 60.00
total_b = order_b_qantity * order_b_rate
print("Total for order B: " + str(total_b))

total_bill = total_a + total_b
print("Total bill amount: " + str(total_bill))

cash_given = 500.00
change = cash_given - total_bill
print("Change to be returned: " + str(change))

budget = 1000.00
paratha_cost = 39
max_parathas = (budget // paratha_cost)
print("Maximum parathas that can be bought with the budget: " + str(max_parathas))

customer_number = 1234567890
remainder = customer_number % 100
print("Remainder when customer number is divided by 100: " + str(remainder))


base_points = 4
multiplier = base_points **3
print("Loyalty points multiplier: " + str(multiplier))


loyalty_points = 50
if loyalty_points > 50:
    print("Customer is eligible for a discount.")
    discount = loyalty_points * 0.1
    print("Discount amount: " + str(discount))

    if discount > 20:
        print("Customer gets an additional bonus discount of 5.")
        discount += 5
        print("Total discount amount: " + str(discount))
    else:
        print("Customer does not get an additional bonus discount.")

elif loyalty_points == 50:
    print("Customer has exactly 50 loyalty points, eligible for a small discount.")
    discount = loyalty_points * 0.05
    print("Discount amount: " + str(discount))

else:
    print("Customer is not eligible for a discount.")   



is_dhaba_open = False
aaloo_paratha_stock = 10

if is_dhaba_open:
    print("Dhaba is open.")
    if aaloo_paratha_stock > 0:
        print("Aaloo paratha is available.")
    else:
        print("Aaloo paratha is out of stock.")
else:
    print("Dhaba is closed.")





list = [1, 2, 3,4,5,6,7,8,9,10]

for number in list:
    print(number)

for number in range(1, 11):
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



def welcome(name = "friends"):
    print(" hi ", name)

    welcome()
    welcome("sahil")


def calculate_total_bill(amount , tax):
    total = amount + (amount * tax / 100)
    return total

bill = calculate_total_bill(1000 , 18)
print("Total Bill =" , bill)


def welcome():
    print(" hi everyone ")

welcome()


marks = 75

if marks >= 90:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
else:
    print("Grade C")




for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()





rows = 5

for i in range(rows):
    print(" " * (rows - i - 1) + "*" * (2 * i + 1))



num = int(input("Enter a number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


a = 10
b = 20
c = 15

if a >= b and a >= c:
    print("Largest:", a)
elif b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


year = 2024

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")




age = 17

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible")





for i in range(1, 6):
    print(str(i) * i)





n = 5

for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()



num = 121
temp = num
rev = 0

while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp //= 10

if rev == num:
    print("Palindrome")
else:
    print("Not Palindrome")




num = 17

for i in range(2, num):
    if num % i == 0:
        print("Not Prime")
        break
else:
    print("Prime")






Count Even and Odd Numbers


numbers = [1, 2, 3, 4, 5, 6]

even = 0
odd = 0

for n in numbers:
    if n % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even =", even)
print("Odd =", odd)






class MyClass:
    className = "MyClass"

    def sayHello(self , name):
        print("Hello , {name}! , i am {self.className}.".format(name=name, self=self))




class calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b != 0:
            return a / b
        else:
            return "Cannot divide by zero"
        
calc = calculator()
print(calc.add(10, 5))
print(calc.subtract(10, 5))
print(calc.multiply(10, 5))
print(calc.divide(10, 5))




class student:
    def __init__(self, name, grade , admission_number):
        self.name = name
        self.grade = grade
        self.admission_number = admission_number

    def details(self):
        return f"{self.name}, ( Admission Number: {self.admission_number}) has a grade of {self.grade}"
    
    student1 = student("sahil", "0", "2025btcs210")
    student2 = student("deo", "96", "2025btcs211")
    print(student1.is_passing())
    print(student2.is_passing())

    print(student1.details())
    print(student2.details())




class encapsulation:
    def __init__(self, value):
        self.__private_variable = value

    def


class areacalculator:
    def areaofcircle(self, radius):
        return 3.14 * radius * radius   
        self.length = length
        self.width = width

    def calculate_area(self):
        return self.length * self.width

        

from abc import ABC, xyz, abstractmethod

class vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass

    class car(vehicle):
        def start_engine(self):
            return "Car engine started"
        
        toyota = car()
        print(toyota.start_engine())


class bankaccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.__balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew {amount}. New balance: {self.__balance}")
        else:
            print("Invalid withdrawal amount or insufficient funds.")

    def get_balance(self):
        return self.__balance













        