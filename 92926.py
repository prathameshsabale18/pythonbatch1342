print( "Employee details")

name = input("Enter name:")
age= int(input("Enter age:"))
emp_id = input("Enter employee ID:")
status = bool (input("is the employee active? (True/False):"))
salary = float(input("Enter salary:"))
years_of_experience = int(input("Enter years of experience:"))
date_of_joining = input("date of joining (YYYY-MM-DD):")
active_on_project = bool(input("are you working on any project (Yes/No)"))
phone = int(input("enter you phone number")) 

print ( " Name:", name, "\n", "Age:", age, "\n", "Employee Id:", emp_id, "\n", "Status:", status, "\n", "Salary:", salary, "\n", "Years of Experience:", years_of_experience, "\n", "Date of Joining:", date_of_joining, "\n", "Active on Project:", active_on_project, "\n", "Phone Number:", phone)


# name = "john"
# age = 23


print(name + str(age))


