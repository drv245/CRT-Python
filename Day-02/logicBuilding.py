#WAP to return multiple values at a time!

def arithmetic(val1,val2):
    add = val_1 + val_2
    sub = val_1 - val_2
    multi = val_1 * val_2
    div = val_1 / val_2

    return add,sub,multi,div

val_1 = int(input("Enter the value 1:"))
val_2 = int(input("Enter the value 1:"))
# print(list(arithmetic(val_1,val_2))) # -->calling function, also this willcome in tuple format!

result = arithmetic(val_1,val_2)
print("Arithmetic result =",result)


