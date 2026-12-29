# WAP to enter day name and check it is weekend or workong day:

def check(day):

    day_kaunsa = input("Enter the day name:")

    if day_kaunsa == 'sunday' or day_kaunsa == 'saturday' or day_kaunsa == 'Sunday' or day_kaunsa == 'Saturday':
        print("It is weekend")  
    else:
        print("It is working day")
print(check('day'))            