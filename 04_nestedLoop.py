# *****
# *****
# *****
# *****
# *****

row = int(input("Enter number of rows : "))

for r in range(1, row + 1):
    for c in range(1, row + 1):
        print("* ", end ="")
    print() # \n


# *****
# *   *
# *   *
# *   *
# *****

row = int(input("Enter number of rows : "))

for r in range(1, row + 1):
    for c in range(1, row + 1):
        if(r == 1 or c == 1 or r == row or c == row or r == c or r + c == row + 1):
            print("* ", end ="")
        else:
            print("  ", end= "")
    print() # \n




# *
# **
# ***
# ****
# *****


row = int(input("Enter number of rows : "))

for r in range(1, row + 1):
    for c in range(1 , r + 1):
        print("* ", end="")
    print()

row = int(input("Enter number of rows : "))
for r in range(1, row + 1):
    # for c in range(row - r + 1, 0, -1):
    for c in range(1, row - r + 2):
        print("  ", end= "")
    for c in range(1, row + 1):
        print("* ", end ="")
    print()

# 12345
# 12345
# 12345
# 12345
# 12345
row = int(input("Enter rows :"))
for r in range(1,row+1):
    for c in range(1,row+1):
        print(c,end="")
    print()