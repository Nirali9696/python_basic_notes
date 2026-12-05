# function : block of code but execute on calling 
# inbuild function and user define 

# print(), input(), range(), type()

# user define :

# syntax : 

# def functionName(parameter):
#     block of code (execute)
#     return(optional)

# functionName(argument)


# def greetings():
#     print("Good morning")


# greetings()
# greetings()
# greetings()


# print("Good night")
# greetings()
# greetings()


# # no para no return 

def show():
    print("Good morning")

show()

# no para yes return


def add():
    num1 = int(input("Enter first number : "))
    num2 = int(input("Enter second number : "))
    return num1 + num2



# ans = add()
# print(ans)
# print(add())
# yes para no return

def sub(num1 , num2):
    print("Answer : ", num1 - num2)



sub(12, 10)
sub(120, 10)
sub(120, 100)

# yes para yes return 



def mul(num1 , num2):
    return num1 * num2


print(mul(12,0))
print(mul(12,1))
print(mul(12,-1))



# default function , *argus , **kwargus 


# range()

def add(num1 = 0, num2 = 0):
    print("Ans : ", num1 + num2)



add(12,13)
add(12)
add()



# *argus  

def info(*argus):
    print(argus)

info()
info(1,2,3,4)
info(1,2,3,4,5,6,6,7,8)

print()
print(1)
print(1,2,3,4,5)


# **kwargus:

def data(**kwargus):
    print(kwargus)


data()
data(id = 1)
data(id = 1, name = "user1", salary = 45000)
data(id = 1, name = "user1", salary = 45000, hobby = "coding")



# Question  : store in dictionary by function 




# key value argument 


def absolute(num1 , num2, num3):
    print("Ans : ", num1 - num2 - num3)


absolute(12,3 , 0)
# sub(3, 12)
absolute(num3 = 3, num2= 12, num1 = 45)



# recursion function : function calling itself

def display(count):
    if(count == 0): # base condition
        return
    print("hello")
    display(count - 1)

display(10)

# non tailing 
# tailing 


def factorial(num):
    if(num <= 1):
        return 1
    return num * factorial(num - 1)

ans = factorial(5)
print("Ans :",ans)

# factorial -> 5: /\120
            # return 5 * /\24
            #  return 4 * /\6
            #   return 3 * /\ 2
            #    return 2 * /\1
            #     return 1

# lambda function 

# one liner code : 

# def square(num):
#     return num**2

# print(square(4))
# print(square(2))
# print(square(55))


square = lambda num : num ** 2
print(square(3))
print(square(4))
print(square(5))

add = lambda x,y : x + y
print("Ans :",add(2,3))
print("Ans :",add(45,5))



# map , filter , reducer 

# map  : same logic on each element , actual length == modified length

l1 = [1,2,3,4,5,6,7]
lnew = list(map(lambda x:x**2,l1))
print(lnew)


def increment(num):
    if(num % 2 == 0):
        return num + 10
    else:
        return num
lnew = []
l1 = [1,2,3,4,5,6,7]
for i in l1:
    lnew.append(increment(i))
print(lnew)
lnew = list(map(increment,l1))
print(lnew)

# l1 = [1,2,3]
# l1.append(2)
# # l1 = [1,2,3,2]
# # l1.insert(3,2)
# # l1 = [1,2,3,2,2]
# print(l1)

# filter : filtering out final length <= actual length

l1 = [12,2,32,4,52,6]
lnew = list(filter(lambda x:x % 2 == 0 and x > 6,l1))
print(lnew)



# reduce : accumulated value , single answer

from functools import reduce

l1 = [1,2,3,4,5]
# x :1,3,6,10,15
# y :2,3,4,5,
# ans = reduce(lambda x,y : x+y,l1)
# print(ans)

temp = []
from functools import reduce

def calculate(accumulate, current):
    if(not(current in temp)):
        temp.append(current)
        # print(accumulate,current)
        # print(temp)
        return accumulate + current
    else :
       return  accumulate
l1 = [11,2,3,4,5,1,2,11,2,4,5]
temp.append(l1[0])
ans = reduce(calculate,l1)
print(ans)