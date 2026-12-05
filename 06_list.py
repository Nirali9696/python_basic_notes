# list : store multiple value in a single container of different datatype, mutable

num1 = 23
num2 = 45

l1 = [23, 45, "hello world", True, 4.5]
# print(l1)
# print(type(l1))

# # index 
l1[2] = "nothing"
print(l1)

# print(l1[0] + l1[1])

# print(l1[0])
# print(l1[1])
# print(l1[2])
# print(l1[3])

# print(len(l1))


for i in range(len(l1)):
    print(i, ":", l1[i])


for i in l1:
    print(i)
    print(i)


l1 = [1,2,3,4,5]

l1[1] = 2.2

print(l1)



# add 
l1 = [1,2,3]
l1.append(4)
l1.append(2)
print(l1)
l1.insert(2,2.5)
print(l1)
l1.extend([5,6,7,8,9,10])
print(l1)


# delete :

l1 = [1,2,3,4,5,6]
print(l1)
l1.pop()
print(l1)
l1.pop(1)
print(l1)
l1.remove(4)
print(l1)
l1.clear()
print(l1)


# sort(), reverse()

l1 = [1,2,0, -45, 9999, 23]
# l1.sort()
# l1.reverse()
l1.sort(reverse = True)
print(l1)



# slicing ,list comprehension


# slicing : indexing (only read)

l1 = [11,22,33,44,55,66,77,88,99,110]
print(l1)
print(l1[:])
print(l1[5:])
print(l1[:8])
print(l1[5:8])
print(l1[::1])
print(l1[::2])
print(l1[3::2])
print(l1[7:2])
print(l1[::-1])
print(l1[2:8:-1])
print(l1[8:2:-1])


# list comprehension 

# l1 = [1,2,3,4,5,...100]

l1 = []
for i in range(1,101):
    l1.append(i)

print(l1)

l1 = [i**2 for i in range(1,101)]
print(l1)

l1 = [i for i  in range(1,101) if i % 2 == 0]
print(l1)

l1 = [[1,2], [3,4], [5,6]]
print(l1)