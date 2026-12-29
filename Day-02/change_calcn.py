# wap for change calculation with repsect to total amount

amount = int(input("Enter the total amount for withdrawal:"))

print(" 100 notes = ",amount//100)
print(" 50 notes = ",(amount%100)//50)
print("20 notes = ",((amount%100)%50)//20)
print("10 notes = ",(((amount%100)%50)%20)//10)
print("5 notes = ",((((amount % 100)% 50)%20)%10)//5)
print("2 notes = ",(((((amount % 100)% 50)%20)%10)%5)//2)
print("1 notes = ",((((((amount % 100)%50)%20)%10)%5)%2))

#