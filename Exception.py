try:
     with open("data.txt", "+a") as f:
        f.writ("\ngood morning again")
        f.seek(0)
        data = f.read()
        print(data)
except:
    # Code that runs if the specific error occurs
    print("You cannot divide by zero!")






name = "user"
marks = 67
print("hello", name, "Your marks :", marks)
print(f"hello : {name} Your marks : {marks}")



