message = input("Enter a word or smthing: ")

count = 0

for ch in message:
    if not ch.isalnum():
        count += 1
print(count)        