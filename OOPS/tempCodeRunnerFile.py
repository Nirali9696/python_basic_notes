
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

# d1.display()
# d2.display()

user = d1.display()
l1 = [user]
for i in range(len(l1)):
    print(l1[i][2])