# Function Without Arguments


from ast import List, Set, Tuple
from doctest import Example
from tokenize import String


from tokenize import String


def greet():
    print("Welcome to Python")

greet()




#  Function With Arguments

def greet(name):
    print("Welcome", name)

greet("Sahil")




#  Function With Return Value


def add(a, b):
    return a + b

result = add(10, 20)
print("Sum =", result)


# Lambda Function


square = lambda x: x * x

print(square(5))




#Recursive Factorial


def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

num = int(input("Enter Number: "))
print("Factorial =", factorial(num))



#Recursive Fibonacci

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

terms = int(input("Enter Terms: "))

for i in range(terms):
    print(fibonacci(i), end=" ")





#Reverse a String


text = input("Enter String: ")

print("Reverse =", text[::-1])

#Palindrome Stringe String


text = input("Enter String: ")

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")



# Count Vowels


text = input("Enter String: ").lower()

count = 0

for ch in text:
    if ch in "aeiou":
        count += 1

print("Vowels =", count)



#Count Consonants


text = input("Enter String: ").lower()

count = 0

for ch in text:
    if ch.isalpha() and ch not in "aeiou":
        count += 1

print("Consonants =", count)





#Count Digits

text = input("Enter String: ")

count = 0

for ch in text:
    if ch.isdigit():
        count += 1

print("Digits =", count)



# Count Words

sentence = input("Enter Sentence: ")

words = sentence.split()

print("Total Words =", len(words))




#Convert to Uppercase


text = input("Enter String: ")

print(text.upper())



#Convert to Lowercase


text = input("Enter String: ")

print(text.lower())




#String Slicing

text = input("Enter String: ")

print("First 5 Characters:", text[:5])
print("Last 5 Characters:", text[-5:])
print("Middle Characters:", text[2:7])




#Replace String


text = input("Enter a string: ")
old = input("Enter word to replace: ")
new = input("Enter new word: ")

result = text.replace(old, new)
print("Updated String:", result)




# Split String


text = input("Enter a sentence: ")

words = text.split()

print(words)




#Join String


words = ["Python", "with", "DSA"]

sentence = " ".join(words)

print(sentence)



#List Creation

numbers = [10, 20, 30, 40, 50]

print(numbers)



#List Append

numbers = [10, 20, 30]

numbers.append(40)

print(numbers)




#List Insert


numbers = [10, 20, 40]

numbers.insert(2, 30)

print(numbers)



#List Remove

numbers = [10, 20, 30, 40]

numbers.remove(20)

print(numbers)




#List Sort

numbers = [45, 12, 78, 9, 34]

numbers.sort()

print(numbers)



#List Reverse

numbers = [10, 20, 30, 40, 50]

numbers.reverse()

print(numbers)


#Tuple Example

student = ("Sahil", 19, "CSE")

print(student)
print(student[0])
print(student[1])



#Set Example

numbers = {10, 20, 30, 40, 20, 30}

print(numbers)


#Dictionary Example

student = {
    "Name": "Sahil",
    "Age": 19,
    "Branch": "CSE"
}

print(student)
print(student["Name"])



#Update Dictionary


student = {
    "Name": "Sahil",
    "Age": 19
}

student["Age"] = 20
student["Branch"] = "CSE"

print(student)



#List Comprehension

square = [x*x for x in range(1,11)]

print(square)




#Exception Handling

try:
    a = int(input("Enter First Number: "))
    b = int(input("Enter Second Number: "))

    print("Division =", a / b)

except ZeroDivisionError:
    print("Division by zero is not allowed.")

except ValueError:
    print("Please enter valid numbers.")

finally:
    print("Program Ended.")