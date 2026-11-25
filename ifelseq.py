# # Write a program to check a username first and then check the password only if the username is correct.

# username = input("Enter username: ")


# if (username == "admin"):
# 	print("Username is correct")
	
# 	password = input("Enter password: ")
	
# 	if (password == "pass1815"):
# 		print("Login Successful")
# 	else:
# 		print("Wrong Password")
# else:
# 	print("Wrong username")


# # 22. Write a program to check whether a person is 
# # atleast 18 years old and then check whether they are registered to vote.

# age = int(input("Enter your age :"))

# if age >=18 and age<=100:
#     print(" eligible to vote")

#     registered = input("are u reqistered to vote? (yes/no) :")

#     if registered.lower() == "yes":
#         print("You are eligible to vote")
#     else:
#         print("Not eligible to vote")

# else: print ("not eligible to vote")
		

# 23. Write a program to check whether a student has 
# passed; if passed, check whether the student has scored at
# least 75 marks for distinctio

# marks = int(input("Enter your Marks:"))

# if marks >= 40 and marks <= 100:
#     print("PASS")
#     if marks >= 75:
#         print("DISTINCTION")

# elif marks < 40 and marks >= 0:
#         print("FAIL")

# else: print("Invalid Marks")

#Write a program to check whether a number is positive; 
# if positive, check whether it is even or odd.

num= int(input("enter any number="))

if num > 0:
    print("Number is Positive")
    
    if num % 2 == 0:
        print("Number is even")
    else:
        print("Number is odd")
else: 
    print("Number is negative")