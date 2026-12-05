# encapsulation : bundling 


class Bank:
    def __init__(self,accNum , balance, pin): # dunder method 
        self.accNum = accNum # class Variable , public
        self.__balance = balance # private variable 
        self.__pin = pin

    def show_balance(self,password):
        if(self.__pin == password):
            print("Balance :", self.__balance)
        else:
            print("Wrong password!!!")
 


c1 = Bank(1234, 5000, 12)
# print("Acc :",c1.accNum)
# print("Balance :",c1.__balance)
c1.show_balance(11)
c1.show_balance(12)

# withdrawl , deposite
class Bank:
    def __init__(self,AccNo,Balance,pin):
        self.AccNo = AccNo
        self.__balance = Balance
        self.__pin = pin
    def showBalance(self,password):
        if(password == self.__pin):
            print("Balance : ",self.__balance)
        else:        
            print("Wrong Password")

    def deposite(self,amount):
        self.__balance += amount
        print("Done!!!")
    def withdrawl(self, amount):
        if(amount >= self.__balance):
            print("insufficient")
        else:
            self.__balance -= amount 
            print("Done!!!")


               
# c1 = Bank(1234,5000,0,0,1122)
# c1.ShowDetail(1122)
# c1 = Bank(1234,5000,6000,0,1122)
# c1 = Bank(1234,5000,6000,2000,1122)
c1 = Bank(1234,5000,123)
c1.showBalance(123)
c1.deposite(2500)
c1.showBalance(123)
c1.withdrawl(500)
c1.showBalance(123)

# if else : advance question 
# note counting 
amount = int(input("Enter amount in Rs: "))

notes_500 = amount // 500
amount = amount % 500

notes_200 = amount // 200
amount = amount % 200

notes_100 = amount // 100
amount = amount % 100

notes_50 = amount // 50
amount = amount % 50

notes_20 = amount // 20
amount = amount % 20

notes_10 = amount // 10
amount = amount % 10


notes_5 = amount // 5
amount = amount % 5


notes_2 = amount // 2
amount = amount % 2

notes_1 = amount // 1
amount = amount % 1

print("₹500 notes:", notes_500)
print("₹200 notes:", notes_200)
print("₹100 notes:", notes_100)
print("₹50 notes:", notes_50)
print("₹20 notes:", notes_20)
print("₹10 notes:", notes_10)
print("₹5 notes/coins:", notes_5)
print("₹2 coins:", notes_2)
print("₹1 notes:", notes_1)

# 2523 : 500 : 5 ,20 : 1, 2 : 1 , 1 : 1
# 25467: 500 : 50: 20 : 2, 50: 1 , 10 : 1 , 5 : 1 , 2 : 1
# For input 2860, the output would be:

# ₹500 notes: 5
# ₹200 notes: 1
# ₹100 notes: 1
# ₹50 notes: 1
# ₹20 notes: 0
# ₹10 notes: 1

