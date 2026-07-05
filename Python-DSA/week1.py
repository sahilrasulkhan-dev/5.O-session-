print("Hello, World!")


name = "Sahil"
age = 19
city = "Garhwa"

print("Name:", name)
print("Age:", age)
print("City:", city)



name = input("Enter your name: ")
print("Welcome", name)




# data types

a = 10
b = 10.5
c = "Python"
d = True

print(type(a))
print(type(b))
print(type(c))
print(type(d))



a = "100"

print(int(a))
print(float(a))




# Arithmetic Operators

a = 20
b = 5

print("Addition =", a + b)
print("Subtraction =", a - b)
print("Multiplication =", a * b)
print("Division =", a / b)
print("Modulus =", a % b)
print("Exponent =", a ** b)
print("Floor Division =", a // b)




# Relational Operators

a = 10
b = 20

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)


# Logical Operators
c = True
d = False

print(c and d)
print(c or d)
print(not c)


# assignment operators

a = 10

a += 5
print(a)

a -= 2
print(a)

a *= 3
print(a)



# bitwise operators

a = 5
b = 3

print("AND =", a & b)
print("OR =", a | b)
print("XOR =", a ^ b)
print("Left Shift =", a << 1)
print("Right Shift =", a >> 1)


# If Statement


age = int(input("Enter age: "))

if age >= 18:
    print("Eligible to Vote")



# If-Else


num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")



# Nested If


num = int(input("Enter a number: "))

if num > 0:
    if num % 2 == 0:
        print("Positive Even")
    else:
        print("Positive Odd")
else:
    print("Negative Number")



# Program 14: Largest of Three Numbers



a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest =", a)
elif b >= a and b >= c:
    print("Largest =", b)
else:
    print("Largest =", c)



# Program 15: Positive, Negative or Zero
num = int(input("Enter a number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero") 



# Program 16: Leap Year


year = int(input("Enter Year: "))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")


# Program 17: Simple Calculator



a = float(input("Enter First Number: "))
b = float(input("Enter Second Number: "))

print("Choose Operation")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter Choice: "))

if choice == 1:
    print("Answer =", a + b)
elif choice == 2:
    print("Answer =", a - b)
elif choice == 3:
    print("Answer =", a * b)
elif choice == 4:
    if b != 0:
        print("Answer =", a / b)
    else:
        print("Division by zero not possible")
else:
    print("Invalid Choice")



# Program 18: Print Numbers using For Loop



for i in range(1, 11):
    print(i)



# Program 19: Print Numbers using While Loop


i = 1
while i <= 10:
    print(i)
    i += 1



# Program 20: Demonstrate Break


for i in range(1, 11):
    if i == 6:
        break
    print(i)

    
# Program 21: Demonstrate Continue



for i in range(1, 11):
    if i == 5:
        continue
    print(i)


    
# Program 22: Demonstrate Pass



for i in range(1, 6):
    if i == 3:
        pass
    print(i)



# Program 23: Star Pattern


rows = 5

for i in range(1, rows + 1):
    print("*" * i)
    

# Output:
# *
# **
# ***
# ****
# *****


# Program 24: Inverted Star Pattern


rows = 5

for i in range(rows, 0, -1):
    print("*" * i)

# Output:

# *****
# ****
# ***
# **
# *




# Program 25: Number Pattern



rows = 5

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


# Output:
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5




# Program 26: Multiplication Table



num = int(input("Enter Number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)



# Program 27: Factorial

num = int(input("Enter Number: "))

fact = 1

for i in range(1, num + 1):
    fact *= i

print("Factorial =", fact)


# Program 28: Fibonacci Series

n = int(input("Enter Number of Terms: "))

a = 0
b = 1

for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c


# Program 29: Prime Number

num = int(input("Enter Number: "))

if num < 2:
    print("Not Prime")
else:
    prime = True

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            prime = False
            break

    if prime:
        print("Prime Number")
    else:
        print("Not Prime")


# Program 30: Armstrong Number

num = int(input("Enter Number: "))

temp = num
power = len(str(num))
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** power
    temp //= 10

if total == num:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")