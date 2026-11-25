# # 1- PERSON

# class Person:
#     def details (self):
#       print("Name:", self.name)
#       print("Age:", self.age)
#       print("City:", self.city)

# p1=Person()

# p1.name= "john"
# p1.age= 32
# p1.city= "New York"

# p1.details()

# 2. Car Class

# class Car:
#     def used_cars(self):
#        print("car name:", self.name)
#        print("car model:", self.model)
#        print("car year:", self.year)
#        print("car price:", self.price)

# autocar = Car()
# autocar.name = "BMW"
# autocar.model = "X5"    
# autocar.year = 2020
# autocar.price = 50000

# autocar.used_cars()


#3 calculator class


#4 shopping cart management

# class shopcart:
   
#    def set_details(self):
#       # print("customer name:", self.customer_name)
#       # print("product name:", self.product_name)
#       # print("product price:", self.product_price)
#       # print("product quantity:", self.product_quantity)

#       self.customer_name= input("Enter customer name:")
#       self.product_name= input("Enter product name:")
#       self.product_price= int(input("Enter product price:"))
#       self.product_quantity= int(input("Enter product quantity:"))

#    def total(self):
#       total_price= self.product_price * self.product_quantity
#       print("Total price:", total_price)



# e1= shopcart()

# # e1.customer_name= "john"
# # e1.product_name= "laptop"
# # e1.product_price= 1000
# # e1.product_quantity= 2
# e1.set_details()
# e1.total()

#5 library management system

class Library:

    def about(self):
        self.book_name=input("Enter book name:")
        self.price=input("Enter price:")
        self.author=input("Enter author name:")

    def issue(self):
        if self.availability==True:
            print("Book is available for issue")
        else:
            print("Book is not available for issue")
    def return_book (self):  
        self.return_days=input("Enter no. of days book kept:")

        if self.return_days <= 30:
            print("Book returned on time")
        else:
            print("Book returned late. Fine applicable")

b1=Library()
b1.about()
b1.issue()
b1.return_book()

#Electricity bill management system

