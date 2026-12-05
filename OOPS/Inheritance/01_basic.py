
# simple inheritance 

# class Parent:
#     def car(self):
#         print("car")

# class Child(Parent):
#     def cycle(self):
#         print("cycle")

# p = Parent()
# p.car()

# c = Child()
# c.cycle()
# c.car()

# class Arithmetic:
#     def show(self):
#         print("Changing numerical values")

# class Add(Arithmetic):
#     def add(self):
#         print("Adding!!!")


# mulilevel inheritance
class GrandParent:
    def grandParent(self):
        print("grandParent")

class Parent(GrandParent):
    def parent(self):
        print("parent")

class Child(Parent):
    def child(self):
        print("child")

c = Child()
c.grandParent()
c.parent()
c.child()
# multiple inheritance

class Father:
    def car(self):
        print("car")
class Mother:
    def car2(self):
        print("car2")

class Son(Father, Mother):
    def cycle(self):
        print("cycle")

s1 = Son()
s1.car()
s1.car2()
s1.cycle()
# hierarchical
class Parent:
    def car(self):
        print("car")

class Son1(Parent):
    def son1(self):
        print("son1")

class Son2(Parent):
    def son2(self):
        print("son2")

s1 = Son1()
s2 = Son2()
s1.son1()
s1.car()

s2.son2()
s2.car()

# hybrid : 

#    A
#   / \
#  B   C
#   \ /
#    D

# ambigious error 
class A:
    pass

class B(A):
    pass
class C(A):
    pass
class D(B,C):
    pass


print(D.mro())

# mro : method resolution order
