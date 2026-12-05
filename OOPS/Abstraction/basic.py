# abstraction : hiding 

from abc import ABC , abstractmethod

class Rbi(ABC):  # abstract class , cannot create object
    @abstractmethod
    def loan(self):
        pass
    @abstractmethod
    def interest(self):
        pass
    def display(self):  # concrete method 
        print("i'm the best!!!")

class Bob(Rbi):
    def display(self):
        print("i'm the best")
    def loan(self):
        print("8.9%")
    def interest(self):
        print("7.8%")

class Sbi(Rbi):
    def display(self):
        print("i'm the best")
    def loan(self):
        print("9%")
    def interest(self):
        print("7.5%")
# rbi = Rbi()  # cannot create object

c1 = Bob()
c1.display()
c1.loan()
c1.interest()

sbic1 = Sbi()