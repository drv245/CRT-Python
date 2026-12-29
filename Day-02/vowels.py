# name = "dhruvrathi"
# count = 0

# for i in name:
#     if i in "aeiou":
#         count += 1
# consonant = len(name) - count
# print(count,consonant)       

# v = ['a','e','i','o','u']
# w = input("Enter the word where we will search the vowels:")

# 3. Count the vowels
s = input("Enter a word:")
count = 0
for ch in s:
    if ch.lower() in "aeiou":
        count += 1
print(count)