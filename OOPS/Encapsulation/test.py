class Bank:
    def __init__(self,AccNo,Balance,Deposite,Withdraw,pin):
        self.AccNo = AccNo
        self.__balance = Balance
        self.Deposite = Deposite
        self.Withdraw = Withdraw
        self.__pin = pin
    def ShowDetail(self,password):
        if(self.__pin == password):
            if(self.Deposite != 0):
                self.__balance = self.__balance + self.Deposite
            if(self.Withdraw != 0 and self.__balance > 5000):
                amount = self.__balance - self.Withdraw
                if amount >= 5000 :
                    self.__balance = amount
                else:
                    print("Insufficiant Balance or you have to keep 5000 : ",self.__balance)
            
            print("Deposite Amount : ",self.Deposite)
            print("Withdraw Amount : ",self.Withdraw)
            print("Balance : ",self.__balance)
        else:
            print("Wrong Password")
        
# c1 = Bank(1234,5000,0,0,1122)
# c1.ShowDetail(1122)
# c1 = Bank(1234,5000,6000,0,1122)
# c1 = Bank(1234,5000,6000,2000,1122)
c1 = Bank(1234,5000,6000,10000,1122)
c1.ShowDetail(1122)



