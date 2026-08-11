# mydict = {
#     "name": "Aaditya",
#     "Role": "Software Engineer",
#     "Employee ID": 12345
# }

# print(mydict)
# print(type(mydict))

mydict = {
    101: "prashant",
    102: "Aaditya",
    "103": "ashish",
    "104": "mohini",
    101: "ashish",
    104: "ashish"
}

print(mydict)

a = mydict[102]
print(a)

mydict[102] = "peter"
print(mydict)

# for x in mydict:
#     print(x)

# for x in mydict.values():
#     print(x)

# if i have to add new key and value pair in my dictionary
mydict["mobile_no"] = 435435254
print(mydict)

mydict.pop(101)
print(mydict)   