# # 1. Student details using positional arguments

# def stud(name, age, branch):
#     print("Name:", name)
#     print("Age:", age)
#     print("Branch:", branch)

# stud("Prathamesh", 21, "ENTC")


#2input inside a function

# def student():
#     name = input("Enter name: ")
#     age = int(input("Enter age: "))

#     print("Name:", name)
#     print("Age:", age)

# student()

#3.greeting using keywords

# def greet(name, city):
#     print("Hello", name)
#     print("You are from", city)

# greet(name="erik" , city="New York")

#4.volume of a cuboid using positional arguments

# def volume(len, brd, ht):
#     vol = len* brd* ht
#     print("volume = ", vol)
# volume(2,3,4)

#5.global variable using gobal keyword

# a =29

# def num():
#     global a
#     b =21
#     print("Inside function:", b)

# num()

# print("Outside function:", a)   

#6. taking input outside and passing it to a function
def add(a, b):
    print("Addition:", a + b)

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

add(x, y)