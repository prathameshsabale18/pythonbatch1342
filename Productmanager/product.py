from abc import ABC, abstractclassmethod

class Product(ABC):

    @abstractclassmethod
    def display (self):
        pass


