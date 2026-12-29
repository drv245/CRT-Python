# class New:
#     x = 10

#     def display(self):
#         print("Heloo python!")

# obj = New()  --> runtime entity! 
# obj.display()
# print(obj.x)  

# ===> object is a refernce variable.

# __init__
# class NewClass:
#     def __init__(self):
#         print("Constructor always execute first")
#     def show(self):    
#         print("Welcome to class level programming")

# obj = NewClass()
# obj.show()
# obj1 = NewClass()

# --> constructor example
# class HOD:
#     def __init__(self,name,email_id,mobile_no):
#         self.name = name
#         self.email_id = email_id
#         self.mobile_no = mobile_no

#     def show(self):
#         print("name = ",self.name)
#         print("age = ",self.email_id)
#         print("rollno = ",self.mobile_no)    


# obj = HOD("Arjun",20202020,"masterjha@gmail.com")
# obj.show()

# Three type of variables --> instance,static,class
# class New:
#     def __init__(self):
#         self.a = 10

# obj1 = New()
# obj2 = New()
# obj3 = New()
# obj1.a = 20
# print(obj1.a)    
# print(obj2.a)    
# print(obj3.a)    

# class college:
#     collegename = "Modern college"

#     def __init__(self):
#         self.studentname = "prashant"


# principal = college()
# teacher = college()
# accountant = college()

# print("principal =", principal.collegename, "...", principal.studentname)
# print("teacher =", teacher.collegename, "...", teacher.studentname)
# print("accountant =", accountant.collegename, "...", accountant.studentname)

# college.collegename = "HBD"
# principal.studentname = "Ashish"

# print("\nAfter modification:")

# print("principal =", principal.collegename, "|", principal.studentname)
# print("teacher =", teacher.collegename, "|", teacher.studentname)
# print("accountant =", accountant.collegename, "|", accountant.studentname)

#@staticmethod --> decorator ( no self is needed in this!)
# class student:
#     @staticmethod
#     def get_personal_detail(firstname,lastname):
#         print("your personal details=",firstname,lastname)

#     @staticmethod
#     def contact_details(mobile_no,roll_no):
#         print("your contact detail=",mobile_no,roll_no)

# student.get_personal_detail("dhruv","rathi")
# student.contact_details(9494949494994,1001)   
     
# declaring instance variable outside a class by using object
class student:
    def __init__(self): # constructor
       self.s_name = "Dhruv"
       self.s_rollno = 101
    def getdata(self):
        self.s_mb = 282828288282 # declaring a instance variable inside a class

obj = student()
obj.getdata()
del obj.s_mb
obj.s_branch = "AIDS"
print(obj.__dict__)   
        
