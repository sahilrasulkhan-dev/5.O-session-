# Bubble Sort


from ast import List
from queue import Queue
from xmlrpc.client import Binary


arr = list(map(int, input("Enter elements: ").split()))

n = len(arr)

for i in range(n):
    for j in range(n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

print("Sorted Array =", arr)







#Optimized Bubble Sort


arr = list(map(int, input("Enter elements: ").split()))

n = len(arr)

for i in range(n):
    swapped = False

    for j in range(n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
            swapped = True

    if not swapped:
        break

print("Sorted Array =", arr)









# Selection Sort


arr = list(map(int, input("Enter elements: ").split()))

n = len(arr)

for i in range(n):
    min_index = i

    for j in range(i + 1, n):
        if arr[j] < arr[min_index]:
            min_index = j

    arr[i], arr[min_index] = arr[min_index], arr[i]

print("Sorted Array =", arr)







# Insertion Sort


arr = list(map(int, input("Enter elements: ").split()))

for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1

    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1

    arr[j + 1] = key

print("Sorted Array =", arr)







# Merge Sort


def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left = arr[:mid]
        right = arr[mid:]

        merge_sort(left)
        merge_sort(right)

        i = j = k = 0

        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1

        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1

arr = list(map(int, input("Enter elements: ").split()))
merge_sort(arr)

print(arr)









# Quick Sort



def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]

    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)

arr = list(map(int, input("Enter elements: ").split()))

print(quick_sort(arr))








# Counting Sort


arr = list(map(int, input("Enter elements: ").split()))

maximum = max(arr)
count = [0] * (maximum + 1)

for num in arr:
    count[num] += 1

sorted_arr = []

for i in range(len(count)):
    sorted_arr.extend([i] * count[i])

print(sorted_arr)








# Stack using List


stack = []

stack.append(10)
stack.append(20)
stack.append(30)

print(stack)





# Stack Push Operation


stack = []

element = int(input("Enter element: "))

stack.append(element)

print(stack)







# Stack Pop Operation


stack = [10, 20, 30]

if stack:
    print("Removed:", stack.pop())

print(stack)







# Queue using List


queue = []

queue.append(10)
queue.append(20)
queue.append(30)

print(queue)






# Queue Enqueue


queue = [10, 20]

element = int(input("Enter element: "))

queue.append(element)

print(queue)






# Queue Dequeue


queue = [10, 20, 30]

if queue:
    print("Removed:", queue.pop(0))

print(queue)








# Decimal to Binary


num = int(input("Enter Decimal Number: "))

print(bin(num)[2:])








# Binary to Decimal


binary = input("Enter Binary Number: ")

decimal = int(binary, 2)

print(decimal)



