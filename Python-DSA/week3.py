#Array Input

from ast import Delete
from multiprocessing.dummy import Array
from typing import Union
from xml.dom.minidom import Element
from xmlrpc.client import Binary


arr = list(map(int, input("Enter elements: ").split()))

print("Array =", arr)




# Display Array

arr = [10, 20, 30, 40, 50]

for i in arr:
    print(i, end=" ")


    
# Sum of Array


arr = list(map(int, input("Enter elements: ").split()))

total = sum(arr)

print("Sum =", total)



# Average of Array

arr = list(map(int, input("Enter elements: ").split()))

average = sum(arr) / len(arr)

print("Average =", average)




# Maximum Element in Array

arr = list(map(int, input("Enter elements: ").split()))

maximum = arr[0]

for i in arr:
    if i > maximum:
        maximum = i

print("Maximum Element =", maximum)




# Minimum Element in Array


arr = list(map(int, input("Enter elements: ").split()))

minimum = arr[0]

for i in arr:
    if i < minimum:
        minimum = i

print("Minimum Element =", minimum)





#Reverse an Array

arr = list(map(int, input("Enter elements: ").split()))

arr.reverse()

print("Reversed Array =", arr)




#Copy an Array

arr = list(map(int, input("Enter elements: ").split()))

copy_arr = arr.copy()

print("Copied Array =", copy_arr)



#Merge Two Arrays

arr1 = list(map(int, input("Enter first array: ").split()))
arr2 = list(map(int, input("Enter second array: ").split()))

merged = arr1 + arr2

print("Merged Array =", merged)





# Second Largest Element

arr = list(map(int, input("Enter elements: ").split()))

arr = list(set(arr))
arr.sort()

print("Second Largest =", arr[-2])




# Second Smallest Element

arr = list(map(int, input("Enter elements: ").split()))

arr = list(set(arr))
arr.sort()

print("Second Smallest =", arr[1])




# Count Even Numbers

arr = list(map(int, input("Enter elements: ").split()))

count = 0

for i in arr:
    if i % 2 == 0:
        count += 1

print("Even Numbers =", count)






# Count Odd Numbers


arr = list(map(int, input("Enter elements: ").split()))

count = 0

for i in arr:
    if i % 2 != 0:
        count += 1

print("Odd Numbers =", count)





# Frequency of an Element


arr = list(map(int, input("Enter elements: ").split()))

key = int(input("Enter element to count: "))

count = 0

for i in arr:
    if i == key:
        count += 1

print("Frequency =", count)





# Remove Duplicate Elements


arr = list(map(int, input("Enter elements: ").split()))

unique = []

for i in arr:
    if i not in unique:
        unique.append(i)

print("Array without Duplicates =", unique)




# Insert an Element in an Array


arr = list(map(int, input("Enter elements: ").split()))

element = int(input("Enter element to insert: "))
position = int(input("Enter position: "))

arr.insert(position, element)

print("Updated Array =", arr)




# Delete an Element from an Array


arr = list(map(int, input("Enter elements: ").split()))

element = int(input("Enter element to delete: "))

if element in arr:
    arr.remove(element)
    print("Updated Array =", arr)
else:
    print("Element not found")




#Left Rotate an Array by One Position


arr = list(map(int, input("Enter elements: ").split()))

first = arr.pop(0)
arr.append(first)

print("Left Rotated Array =", arr)



#Right Rotate an Array by One Position


arr = list(map(int, input("Enter elements: ").split()))

last = arr.pop()
arr.insert(0, last)

print("Right Rotated Array =", arr)



#Check if an Array is Sorted


arr = list(map(int, input("Enter elements: ").split()))

flag = True

for i in range(len(arr)-1):
    if arr[i] > arr[i+1]:
        flag = False
        break

if flag:
    print("Array is Sorted")
else:
    print("Array is Not Sorted")






#Linear Search


arr = list(map(int, input("Enter elements: ").split()))

key = int(input("Enter element to search: "))

found = False

for i in range(len(arr)):
    if arr[i] == key:
        print("Element found at index", i)
        found = True
        break

if not found:
    print("Element not found")

    


#Binary Search


arr = list(map(int, input("Enter sorted elements: ").split()))

key = int(input("Enter element to search: "))

low = 0
high = len(arr) - 1

while low <= high:
    mid = (low + high) // 2

    if arr[mid] == key:
        print("Element found at index", mid)
        break
    elif arr[mid] < key:
        low = mid + 1
    else:
        high = mid - 1
else:
    print("Element not found")





#Find Missing Number


arr = list(map(int, input("Enter elements: ").split()))

n = len(arr) + 1

expected = n * (n + 1) // 2
actual = sum(arr)

print("Missing Number =", expected - actual)





#Find Duplicate Elements


arr = list(map(int, input("Enter elements: ").split()))

duplicate = []

for i in arr:
    if arr.count(i) > 1 and i not in duplicate:
        duplicate.append(i)

print("Duplicate Elements =", duplicate)





#Find Largest Difference


arr = list(map(int, input("Enter elements: ").split()))

difference = max(arr) - min(arr)

print("Largest Difference =", difference)




# Union of Two Arrays


arr1 = list(map(int, input("First Array: ").split()))
arr2 = list(map(int, input("Second Array: ").split()))

union = list(set(arr1 + arr2))

print("Union =", union)




#Intersection of Two Arrays


arr1 = list(map(int, input("First Array: ").split()))
arr2 = list(map(int, input("Second Array: ").split()))

intersection = list(set(arr1) & set(arr2))

print("Intersection =", intersection)






# Pair Sum


arr = list(map(int, input("Enter elements: ").split()))

target = int(input("Enter target sum: "))

for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        if arr[i] + arr[j] == target:
            print(arr[i], arr[j])






# Maximum Subarray Sum (Kadane's Algorithm)


arr = list(map(int, input("Enter elements: ").split()))

current_sum = arr[0]
max_sum = arr[0]

for i in arr[1:]:
    current_sum = max(i, current_sum + i)
    max_sum = max(max_sum, current_sum)

print("Maximum Subarray Sum =", max_sum)






# Find All Unique Elements


arr = list(map(int, input("Enter elements: ").split()))

unique = []

for i in arr:
    if arr.count(i) == 1:
        unique.append(i)

print("Unique Elements =", unique)