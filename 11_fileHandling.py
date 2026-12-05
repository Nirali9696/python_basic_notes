# file handling 

# num = int(input("Enter number : "))
# print(num)

# open("FilePath", "mode")
# mode : w(create , write), r(read) , a(update, write)

# f = open("C:/Users/Vishal/OneDrive/Desktop/data.txt", "w") 
# f = open("data.txt", "w")
# # f.write("hello world\n")
# # f.writelines(["hello world1\n", "hello world2\n"])
# f.write("Good morning")
# f.close()


# with open("data.txt", "r") as f:
#     # data = f.read()
#     # data = f.readline()
#     data = f.readlines()
#     print(data[2])
    # newData = data.replace("Good", "Bad")
    # with open("data.txt","w") as f2:
    #     f2.write(newData)


# with open("data.txt", "a") as f:
#     f.write("\nGood morning6")


# special : +w(write , read) , +r(read, write) , +a(append, read)

# with open("data.txt", "+w") as f:
#     f.write("hello world")
#     # (seek , tell)
#     print(f.tell())
#     f.seek(0)
#     data = f.read()
#     print(data)


# with open("data.txt", "+r") as f:
#     f.read()
#     f.write("\na")
#     f.seek(0)
#     data = f.read()
#     change = data.split(" ")
#     print(change)
#     change.insert(1,"start")  # ['hello',"Start", 'world\na\na']
#     data = " ".join(change)
#     f.seek(0)
#     f.write(data)



with open("data.txt", "+a") as f:
    f.write("\ngood morning again")
    f.seek(0)
    data = f.read()
    print(data)

try:
     with open("data.txt", "+a") as f:
        f.writ("\ngood morning again")
        f.seek(0)
        data = f.read()
        print(data)
except:
    print("Error")



print("print")
