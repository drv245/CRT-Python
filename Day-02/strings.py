# Strings are immutable


# name = "dhruv"

# print(name[:])  # This will print the entire string "dhruv"
# print(name[:-1])
# name = "dhruvrathi"
# sorted(name)
# print(name)
# for i in name:   # in : membership operator
#     print(i,end=" ")

# Duplicate characters

# name = "dhruvrathi"
# newname = " "


# for i in name:
#     if i not in newname:
#         newname += i
# print(newname)

# reverse a string 

name = "dhruvrathi"
rev = " "

for ch in name:
    rev = ch + rev
print(rev)  
