# # Q1. Bank Account

# class BankAccount:

#     def __init__(self, name, balance):
#         self.__account = name
#         self.__balance = balance

#     def deposit(self, amount):
#         self.__balance += amount
#         print("amount deposited:", amount)

#     def display(self):
#         print("account name:", self.__account)
#         print("account balance:", self.__balance)


# bank = BankAccount("john", 1000)
# bank.deposit(500)
# bank.display()


# Q4. ATM Machine (Intermediate)
# Create a class ATM.
# - Create a private attribute __pin.
# - Create a private attribute __balance.
# - Create a method to verify the PIN.
# - Allow withdrawal only if the PIN is correct and sufficient balance exists.


class ATM:
    def __init__(self, pin, balance):
        self.__pin = pin
        self.__balance = balance

    def verify_pin(self, entered_pin):

        if entered_pin == self.__pin:
            return True
        else:
            return False

    def withdraw(self, amount, entered_pin):
        if self.verify_pin(entered_pin):
            if amount<= self.__balance:
                self.__balance -= amount
                print("withdrawal successful. New balance:", self.__balance)
            else:
                print("insufficient balance.")

        else:
            print("incorrect PIN.")

a1 = ATM("1234", 1000)
entered_pin = input("Enter your PIN: ")
a1.withdraw(100, entered_pin)