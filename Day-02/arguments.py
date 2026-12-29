#--> positional arguments

# def information(firstName,lastName):
#     print(firstName,end=" ")
#     print(lastName)

# information('dhruv','rathi')

# --> keyword argument
# def information(firstName,lastName):
#     print(firstName,end=" ")
#     print(lastName)


# information('ishan','kuche')

# --> default arguments

def cityName(city='nashik'):
    print(city)
cityName('Mumbai')
cityName('pune')
cityName()    

# --> variable length argument

def cityName(*name):
    print(name)

cityName('pune','nagpur','nashik','gaya')


