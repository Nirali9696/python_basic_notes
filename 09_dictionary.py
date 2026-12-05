# dictionary : {key : value}  , mutable

l1 = [1, "user1", 56000,"nowhere"]


info = {
    "id" : 1,
    "name" : "user1",
    "salary" : 56000,
    "address" : "nowhere",
    "id" : 5
}

print(info)
print(type(info))

print(info["salary"])
print(info["id"])

key = info.keys()

print(key)


for i in key:
    # if(i == "name"):
    #     info[i] = "userchanged"
    print(i, ":",info[i])

value = info.values()

print(value)

entry = info.items()
print(entry)



# add  : 
info["salary"] = 50000
print(info)

info["hobby"] = "coding"
print(info)


# delete 
info.pop("address")
print(info)

info.popitem()
print(info)
info.clear()
print(info)
# del info
# print(info)