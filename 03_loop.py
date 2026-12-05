# loop  : same block of code repeatedly execute 

# print("hello world")
# print("hello world")
# print("hello world")
# print("hello world")
# print("hello world")
# print("hello world")
# print("hello world")
# print("hello world")
# print("hello world")
# print("hello world")
# print("hello world")
# print("hello world")
# print("hello world")
# print("hello world")
# print("hello world")

# 1,2,3,4,5.....100



# loop : for , while

# for  : starting or ending known

# syntax :

# for variableName in range():
#     execute

# range(starting(default = 0), ending(exclude), stepping(inc/dec, default = +1))

# for i in range(1,12, 5):
#     # print("hello world")
#     print(i)
# for i in range(10,11, -1):
#     # print("hello world")
#     print(i)


# for i in range(1,10):
#     print(i)
# else:
#     print("loop ended")



# while : ending unknown

i = 1
while(i <= 10):
    print(i)
    i += 1
else:
    print("loop ended")


i = 10
while(i >= 1):
    print(i)
    i -= 1


# continue , break , pass

for i in range(1, 11):
    if(i == 5):
        break   # removes from the current iterating loop 
    print(i)



for i in range(1,11):
    if(i == 5):
        continue  # skip the current iterating loop
    print(i)


for i in range(1,11):
    # pass   # placeholder 
    if(i == 5):
        # pass
        print("i'm five")
        continue
    print(i)



# print("hello world")
# num = int(input(""))




# 3. Write a Python program to print all alphabets from 'a' to 'z' using a
# while loop.

start = input("Enter a starting point : ")
end = input("Enter a ending point : ")


# ascii
# a : 97 : 10010111  --> z : 122
# A : 65 -->               Z : 90
# 32
# print(ord("b"))  # char to number
# print(chr(100))  # number to char

while(start <= end):
    print(start, ord(start), chr(ord(start) - 32), ord(start) - 32)
    start = chr(ord(start) + 1)



# 10. Write a Python program to count the number of digits in a
# given number using a while loop.

# print(1234 % 10)  # access last digit
# print(1234 // 10) # removes last digit

# 1234 : 1234 // 10 : 123 // 10 : 12 // 10 : 1 // 10 : 0

num = int(input("Enter a number : ")) # 123
count = 0   
while(num != 0): # 123, 12, 1, 0
    num = num // 10  # 12, 1, 0
    count += 1 # 1, 2, 3
print("Digit : ", count)

# 11. Write a Python program to find the first and last digit of a
# number using a while loop.

num = int(input("Enter a number : "))  #921
ld = num % 10 # 3, 1
while(num > 9): #123, 12, 1,, 921, 92, 9
    num //= 10 # 12, 1,   92, 9

print("First Digit : ",num)
print("Last Digit : ", ld)

# 13. Write a Python program to swap the first and last digits of a
# number using a while loop.

# 14. Write a Python program to calculate the sum of the digits of a
# number using a while loop.
# 15. Write a Python program to calculate the product of the digits of
# a number using a while loop.
# 16. Write a Python program to enter a number and print its reverse
# using a while loop.
# 17. Write a Python program to check whether a number is a
# palindrome or not using a while loop.

# 24. Write a Python program to find the HCF (GCD) of two numbers
# using a while loop.
# 25. Write a Python program to find the LCM of two numbers using
# a while loop.

# 26. Write a Python program to check whether a number is a prime
# number or not using a while loop.






# 13. Write a Python program to swap the first and last digits of a
# number using a while loop.

# num1 = 34
# num2 = 55
# print(num1)
# print(num2)
# temp = num1  # with container
# num1 = num2
# num2 = temp
# print(num1)
# print(num2)
# num1 = num1 + num2 # 55 + 34: 89   # wihout container
# num2 = num1 - num2 # 89 - 34 : 55
# num1 = num1 - num2 # 89 - 55 : 34
# print(num1)
# print(num2)



# ld = 5 , fd = 1,    5 * 10000 : 4000 + 1 : 4001 + 230 : 4231
num = int(input("Enter your number : ")) # 12345 , 4231
temp = num
count = 0
ld = temp % 10
while(temp > 9): # 1234, 123, 12,1
    temp //= 10 # 123, 12,1
    count += 1 # 1, 2,3
fd = temp
# 1234 % 1000 : 234 - 4: 230
mul = 10**count
ans = ld*(mul) + ((num%(mul)) - ld) +fd
print("Ans : ",ans)



# hcf , prime , armstrong number ,strong , perfect number , fibonacci series 

number = int(input("Enter Number : "))
temp = number
tempDigit = 1
singleDigi = 0
tempStrong = 0
while(number != 0):
    # singleDigi = number % 10
    # tempDigit = tempDigit * singleDigi
     tempDigit = tempDigit * number
    # tempStrong = tempStrong + tempDigit
     number = number - 1
    
print(tempDigit,end="")
# print(tempStrong)