# polymorphism : change
# over loading : same method within same class but different parameters
# over riding


class Addition:

# over-write
    # def add(self, num1 , num2 , num3):
    #     print("Ans :",num1 + num2 + num3)
    # def add(self, num1 , num2):
    #     print("Ans :", num1 + num2)
    # over-write 
    def add(self,*argus):
        sum = 0
        if(len(argus) == 0):
            # print("Ans : ",sum)
            sum = 0
        else:
            for i in argus:
                sum +=  i
        print("Ans : ",sum)

a1 = Addition()
a1.add(12,23,45)
a1.add(12,23)
a1.add()



# over-riding : same method and different class


class Arithmetic:
    def add(self):
        print("arithmetic")

class Add(Arithmetic):
    def add(self):
        print("addition")

ap = Arithmetic()
ap.add()
a1 = Add()
a1.add()


# print(str(5))














class Data:
    def __init__(self,num):  # dunder
        self.num = num

    def __str__(self):
        # return "hello world"
        # return str(self.num)
        return self.num


u1 = Data("101")
u2 = Data("102")
print(u1)
print(u2)


# + : __add__
# - : __sub__
# > : __gt__



class Coordinates:
    def __init__(self, x , y):
        self.x = x
        self.y = y
    def __str__(self):
        return str([self.x, self.y])
    def __add__(self, anything):
        # return "addition"
        return [(self.x + anything.x) , (self.y + anything.y)]
    def display(self):
        print("hello world")
    def __gt__(self, other):
        selfDistance = ((self.x - 0)**2 + (self.y - 0)**2)**0.5
        otherDistance = ((other.x - 0)**2 + (other.y - 0)**2)**0.5
        return (selfDistance > otherDistance)
p1 = Coordinates(3,10)
p2 = Coordinates(5,5)
print(p1)
print(p2)
print("Ans :", p1 + p2) # p1.__add__(p2)  # 1.__add__(2)
print("Larger :", p1 > p2)

# p1.display() # display(p1)
# p2.display()



# len : __len__
# str : __str__
# - : __sub__