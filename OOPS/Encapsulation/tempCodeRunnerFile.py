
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

