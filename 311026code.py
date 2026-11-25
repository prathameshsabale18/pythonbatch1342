#pb batch questions for python

# Check whether a number is even or Odd

# n = input(int("give any number="))

# if n % 2 == 0:
#     print("even")
# else:
#     print("odd")

#check whether num is +ve, -ve, zero

# n = input(int("give any number="))

# if n > 0:
#     print("positive")
# elif n < 0:
#     print("negative")
# else:
#     print("zero")


# # 4. Check num is palindrome or not

# a = 2222
# t = a
# rev = 0

# while a > 0:
#     digit = a % 10 
#     rev = rev * 10 + digit
#     a = a // 10

# if t == rev:
#     print("palindrome",t)
# else:
#     print("Not palindrome",t)


#check the number is prime or not

# a= 221
# s=0

# if a <=1:
#     print("not prime")
# else :
#     for i in range(1, a+1):
#         if a % i == 0:
#             s +=1
#     if s == 2:
#         print("prime")
#     else:
#         print("not prime")


#7 find factorial
# n = int(input("Enter number: "))
# i = 1
# s = 1

# while i <= n:
#     s = s * i
#     i += 1

# print(s)

#9 reverse a string
# s = input("enter string: ")
# rev = ""




##List logic questions

#1.print even and odd from list

# s = [12,23,54,55,321] 

# for i in s:
#     if i % 2 == 0:
#         print("even", i)
#     else :
#         print("odd", i)

#2 count even and odd from list

# s = [12,23,54,55,321,0] 
# even = 0
# odd = 0
# zero = 0

# for i in s:
#     if i % 2 ==0:
#         even +=1
#     elif i == 0:
#         zero += 1
#     else :
#        odd +=1

# print("even count", even)
# print("odd count", odd)
# print("zero count", zero)

# #3. reverse the list without predefined function


# a =[12,212,422,12] 
# rev= a[::-1]
# print(a)

# #using predefined functions

# a =[12,212,422,12] 
# rev= a.reverse
# print(a)

#4. print prime in list

# a= [4,6,8]

# for n in a :
#     s= 0

#     if n > 1:
#         for i in range(1,n+1):
#          if n % i == 0:
#             s += 1

#     if s == 2:
#         print(n)

#     else:
#        print("nothing")

#5.print only string strings

# a=["das", 131,"eee"]

# for i in a:
#     if type(i) == str:
#         print(i)

# #5.print only string strings

# b=["das", 131,"eee"]

# for i in b:
#     if type(i) == int:
#         print(i)


## tuple 

# 1. find max

# a=(12,43,43,55,111,32)
# m=a[0]

# for i in a:
#     if i > m:
#         m = i
# print ("max num =",m)

# a=(12,43,43,55,111,32)
# m=a[0]

# for i in a:
#     if i < m:
#         m = i
# print ("min num =",m)

# ##

# a=(1,2,3)
# m=a[0]

# for i in a:
#         m += i
# print ("sum of num =",m)

# count even and odd from list

# s = (12,23,54,55,321,) 


# for i in s:
#     if i % 2 == 0:
#         print("even", i)
#     # else :
#     #     print("odd", i)



### dict

#display all keys and values of a dictionary

# stud = {"name": "jon", "age": 42, "city" : "pune"

# }

# print(list(stud.items()))


#find total marks of all students
# stud = {"s1": 20, "s2": 42, "s3" : 23

# }
# total=0
# for i in stud:
#     total+=stud[i]

# print("total marks", total)


#displaystudents above 60

stud = {"s1": 20, "s2": 42, "s3" : 23

}
for i in stud:
    if stud[i] >40:
         print("marks above30", i)

   



# #count the numb of student who passed

stud = {"s1": 32, "s2": 42, "s3": 23}

count = 0

for i in stud:
    if stud[i] > 30:
        count += 1
        print("Passed:", i)



###
stud = {"s1": 20, "s2": 42, "s3": 23}

m = 0

for i in stud:
    if stud[i] > m:
        m = stud[i]
        name = i

print(name, m)