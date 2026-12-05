# tuple  : store multiple value in a single container of different dataType but it is immutable (only read)

t1 = (1,2,3,4,5)
print(t1)
print(type(t1))

l1 = list(t1)
print(l1)
l1.append(6)
t1 = tuple(l1)
print(t1)


t1 = ("abc",1)
print(t1)
print(type(t1))


# unpacking :

const = (3.14, 37.1)
pie , temperature = const
print(pie, temperature)


# t1 = (1,2,3,4,5,6,7)

# for i in t1:
#     print(i)

# # slicing

# print(t1[1]) 

# swapping :

pie , temperature = temperature , pie
print(pie , temperature)


t1 = tuple(i**2 for i in range(1,101) if i % 2 == 0)

print(t1)




t1 = (1,2,3)
print(t1)
t1 += ("4",)
print(t1)


# crud :  create  , read , update , delete

# data = [(name , age , marks), (nam2, age2, marks2)]


data = ()

def createData(cdata):
    name = input("Enter your name : ")
    age = input("Enter your age : ")
    marks = input("Enter your marks : ")
    cdata += ((name, age , marks),)
    return cdata

def readData(rdata):
    for i in rdata:
        print("--"*45)
        print(i)
        print("--"*45)


def showWithIndex():
    for i in range(len(data)):
        print(i , ":", data[i])

def updateData(udata): # ((1),(2))
    showWithIndex()
    index = int(input("Enter index to be updated : "))
    print(udata[index])
    innerIndex = int(input("Enter innderIndex : "))
    value = input("Enter value : ")
    udata = list(udata)  # [(1),(2)]
    specificData = udata[index]  # (2)
    specificData = list(specificData) # [2]
    specificData[innerIndex] = value  # [3]
    udata[index] = tuple(specificData)  # [(1),(3)]
    return tuple(udata)# ((1),(3))



def deleteData(ddata):
    showWithIndex()
    index = int(input("Enter index to be deleted : "))
    ddata = list(ddata)
    ddata.pop(index)
    return tuple(ddata)


while(True):
    choice = int(input("Enter 1 to create\nEnter 2 to read\nEnter 3 to Update\nEnter 4 to Delete\nEnter 5 to exit : "))
    if(choice == 1):
        data = createData(data)
    elif(choice == 2):
        readData(data)
    elif(choice == 3):
        data = updateData(data)
    elif(choice == 4):
        data = deleteData(data)
    elif(choice == 5):
        break
    else:
        print("Enter between 1 - 5")



# t1 = (1,2,3,4)
# t1 += (5,)
# print(t1)

# t1 = (2,)
# print(t1)