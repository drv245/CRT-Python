# wap to accept any one character and check that entered character is upper case,lower case,digit,special symbol and according to that display proper message!

accept = input("Enter any one character: ")

if accept.isupper():
    print("The entered character is an upper case letter.")
elif accept.islower():
    print("The entered character is a lower case letter.")  
elif accept.isdigit():
    print()    