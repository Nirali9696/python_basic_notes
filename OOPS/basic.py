# oops  : object oriented programming 
# class : blue print 
# object: real entity 


# class
# function
# loop
# ifelse
# variable


# def hello():
#     pass

class Greeting:  # class creation
    def show(self):  # method / propeties 
        print("good morning")


g = Greeting() # object creation
g.show()

# constructor : speical method which call itself on object creation , initialize




class Data:
    def __init__(self, id,name, salary):
        # print("hello constructor!!!")
        self.id = id   # class variable / attribute 
        self.name = name
        self.salary = salary
        

    def display(self):
        print("Id :",self.id)
        print("Name :",self.name)
        print("Salary :",self.salary)
        
d1 = Data(1, "user1", 56000)
d2 = Data(2, "user2", 66000)
d3 = Data(3, "user3", 75000)
d4 = Data(4, "user4", 100000)
d5 = Data(5, "user5", 22000)
d6 = Data(6, "user6", 10000)
l1 = [d1,d2,d3,d4,d5,d6]
maxsalary = l1[0].salary
for i in range(len(l1)):
    if (l1[i].salary >=  maxsalary):
        maxsalary = l1[i].salary
print("Highest Salary : ",maxsalary)


