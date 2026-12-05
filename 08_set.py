# set :store unique value, mutable

l1 = [1,2,1,1,2,1,3,2,1,2]
t1 = (1,2,1,1,2,1,3,2,1,2)
s1 = {1,2,3,3,1,1,2,1,3,2,1,2,3}
print(l1)
print(t1)
print(s1)

for i in s1:
    print(i)


s1.add(67)
s1.add(3)
print(s1)
s1.update({23,121,0,23,0,1,2,3,-9})
print(s1)

s1.pop()
print(s1)
s1.discard(-9)
print(s1)
s1.clear()
print(s1)

# del s1
# print(s1)