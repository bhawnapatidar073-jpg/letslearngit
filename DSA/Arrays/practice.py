# OOP concepts 
# there is a class and a object
# Class is a blueprint and objects is an instance of the class 
# creating class 
class student:
    name = "veer"


# creating object
s1 = student()
print(s1.name)

#  init function
class student:
    
    def __init__(self , fullname):
    
     self.name = fullname
     
    s1 = student("karan")
    print(s1.name)


