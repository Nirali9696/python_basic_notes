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
