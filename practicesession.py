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


# set1 = {10, 20, 30, 40, 50}
# set2 = {30, 40, 50, 60, 70}

# common = set1.intersection(set2)

# print(common)

#without intersection

# set1 = {10, 20, 30, 40, 50}
# set2 = {30, 40, 50, 60, 70}

# common = set()

# for num in set1:
#     if num in set2:
#         common.add(num)

# print(common)


# 4. Set – Unique Elements
# Write a program to find elements that are present in the first set but not in the second set.

# Input:
# set1 = {1, 2, 3, 4, 5}set2 = {3, 4, 5, 6, 7}


# Expected Output:
# {1, 2}

# set1 = {1, 2, 3, 4, 5}
# set2 = {3, 4, 5, 6, 7}


# unique = set()

# for num in set1:
#     if num not in set2:    #mistake- if not in numbers
#         unique.add(num)

# print(unique)

# 5. Tuple – Find Maximum and Minimum
# Write a program to find the maximum and minimum values from a tuple without using max() and min().

# Input:
# numbers = (45, 12, 78, 23, 90, 5)


# Expected Output:
# Maximum: 90
# Minimum: 5

# numbers = (45, 12, 78, 23, 90, 5)

# maximum = numbers[0]
# minimum = numbers[0]

# for num in numbers :

#     if num > maximum:
#         maximum = num
#     if num < minimum:
#         minimum = num

#     elif num > minimum and num != maximum:
#         minimum = num

# print("Maximum = ", maximum)
# print("Minimum = ", minimum)

# 6. Dictionary – Student Marks
# Create a dictionary containing student names and their marks.

# Write a program to:
# - Display all student names and marks.
# - Find the student who scored the highest marks.
# - Calculate the average marks.
# - Display students who scored more than 60.
# Input:
# students = {    "Rahul": 75,    "Amit": 45,    "Sneha": 90,    "Priya": 65,    "Rohit": 55}



students = {
    "Rahul": 75,
    "Amit": 45,
    "Sneha": 90,
    "Priya": 65,
    "Rohit": 55
}

#displays all students and marks
for name, marks in students.items():
    print(name, marks)

#student who scored the highest marks.

highest = 0
student = ""

for name, marks in students.items():
    if marks > highest :
        highest = marks
        student = name
print("highest marks student --", student)
print("marks obtained--", highest)

# Calculate the average marks.

total = 0

for marks in students.values():
   total = total+marks

average= total / len(students)

print("average marks-->", average)



# Display students who scored more than 60.

for name, marks in students.items():
    if marks > 60:
        print("students who scroed more than 60-->",name, marks)