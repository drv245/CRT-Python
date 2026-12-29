# name = input("Enter a name:")

# left = 0
# right = len(name) - 1
# is_palindrome = True

# while left < right:
#     if name[left] != name[right]:
#         is_palindrome = False

#     left += 1
#     right -= 1
# if is_palindrome:
#     print(True)  
# else:
#     print(False)   

# Without loop ( test cases)

name = "racecar"

if name == name[::-1]:
    print("palindrome")
else:
    print("not")
