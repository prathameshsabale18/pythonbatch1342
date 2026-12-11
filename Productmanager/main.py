 
from product import Product

class Manage(Product):

    def __init__(self,pid, name, client, price):

        self.__pid = pid
        self.__name = name
        self.__client = client
        self.__price = price


def get_pid(self):
    return self.__pid


def get_name(self):
    return self.__name

def get_client(self):
    return self.__client

def get_price(self):
    return self.__price



def set_name(self, name):
 self.__name = name


def set_client(self, client):
 self.__client = client


def set_price(self, price):
 self.__price = price


def display(self):
   print("Product_id:", self.__pid)
   print("Product_name:", self.__name)
   print("Client_name:", self.__)



    

# Product = []

# class add_products:
#     def __init__(self):
        
