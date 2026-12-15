# 1. List – Remove Duplicate Elements
# Write a Python program to remove duplicate elements from a list without using set().

# numbers = [10, 20, 10, 30, 20, 40, 50]

# unique = []

# for num in numbers:
#     if num not in unique:    #mistake- if not in numbers
#         unique.append(num)

# print(unique)


# 2. List – Find Second Largest Number
# Write a program to find the second-largest number from a list without using the sort() method.

# Input:
# numbers = [10, 50, 30, 80, 60, 80]


# Expected Output:
# Second Largest: 60

# numbers = [10, 50, 0, 80, 60, 80, 76]

# largest = numbers[0]
# slargest = numbers[0]


# for num in numbers :

#     if num > largest:
#         slargest = largest
#         largest = num

#     elif num > slargest and num != largest:
#         slargest = num

# print("second largest= ", slargest)


# 3. Set – Common Elements
# Write a program to find common elements between two sets.

# Input:
# set1 = {10, 20, 30, 40, 50}set2 = {30, 40, 50, 60, 70}


# Expected Output:
# {30, 40, 50}


set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}

common = set1.intersection(set2)

print(common)