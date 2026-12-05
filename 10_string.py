# string : "" or  immutable

name = "    firstname middlename laStname   "
# name[0] = "F"
print(name)
# print(type(name))

# split , join , replace , strip
name1 = name.strip()
print(name1) 
name2 = name1.split(" ")
print(name2)
# for i in name2:
#     print(i)
# print(name2[0]+"@company.com")
name3 = " | ".join(name2)
print(name3)

nameFinal = name3.replace("laStname", "lastname")

print(nameFinal)






data = "hello"

for i in data:
    print(i)

print()
# slicing 
print(data[0])
print(data[::-1])


# lower(), upper(), capitalize(), title(), islower(), isupper(), isdigit(), isalph(), idalphnum()
print("helLo".lower())
print("helLo".upper())
print("hello world".capitalize())
print("hello world".title())
print("TY".islower())