# class Subject:
#     def printmethod(self):
#         print("Hello world")
#     def subname(self,name):
#         self.name=name
#         print("subject name:",name)
# s1=Subject() #object is created using the like class name constructor (Classname())
# s1.name="gayle"
# s1.printmethod()
# s1.subname("EVS")

# This:
# obj.display()
# Python internally converts it into, so it becomes
# Student.display(obj)

#moving on to the constructor
# class Student:
#     def __init__(self,name=None,age=None): it is automatically called every time an object is created. 
#         self.name=name
#         self.age=age
#     def display(self):
#         print("Name:",self.name,"\nage:",self.age)
# obj1=Student()
# obj2=Student("mohan")
# obj2.display()
# obj3=Student("roshan",42)
# obj3.display()

# When you do:
# obj = MyClass()

# Python internally does:
# obj = MyClass.__new__(MyClass)
# MyClass.__init__(obj)

# __new__() → Actual Object Creator
# This method:
# creates object
# allocates memory
# returns object reference


# | Method       | Purpose           |
# | ------------ | ----------------- |
# | `__new__()`  | create object     |
# | `__init__()` | initialize object |
# | `__del__()`  | destructor        |

# We can create something that behaves like another constructor using @classmethod.
# These are called:
# Alternative Constructors
# But remember:
# Only __init__() is the real constructor automatically called during object creation.
# Class methods are just another way to create objects.

# but class methods we have to call explicitly like below ex code:

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @classmethod
    def default_employee(cls):   #Employee.default_employee()
                                 #Employee.default_employee(Employee) --> that cls =Employee (cls -> Class)
        print(cls) #it print like this <class '__main__.Employee'> because cls points to class itself
        return cls("Unknown", 10000) #this return values to the __init__ constructor
e1 = Employee.default_employee()  #here we call that method   
print(e1.name)
print(e1.salary)

# Python has only one real constructor: __init__().
# But we can simulate alternative constructors using @classmethod.
        # Why Use Alternative Constructors?
        #     Suppose data comes from:
        #        file ,database ,CSV ,JSON ,formatted string
        #   Alternative constructors help create objects easily.
#instance means object
# instance vs class variable
class Vehicle:
    name="Four wheeler"
    def __init__(self,brand="None"):
        self.brand=brand
v1=Vehicle("audi")
print(v1.brand)
v2=Vehicle()
print(v2.name)
v2.name="two wheeler"
print(v2.name) #python first checks the instance variable value if not in that ten class variable
v3=Vehicle()
print(v3.name)
Vehicle.name="Bike"
print(v3.name)
v4=Vehicle()
print(v4.name)


# instance method vs class method vs static method
#instance method
class Student:

    school = "ABC"

    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name)
        print(Student.school)


s1 = Student("Bala")

s1.display()

# display()
# is instance method because:
# it uses self
# called using object
# can access both:
# object data like name variable
# class data like school variable

#class method
# uses cls
# works with class data
# belongs to class, not specific object
# here use @ -decorator used
# “it shows ,This method should behave as a class method.”

class Test:

    @classmethod
    def show(cls):
        print("Hello")

 #Now Python treats it as class method.
#  Class methods mainly access:

# class variables
# class-level operations
   # ----------------------------
# class Student:

#     school = "ABC"

#     def __init__(self, name):
#         self.name = name

#     @classmethod
#     def show(cls):
#         print(cls.name)  it will show attribute error because name belongs to intance method ,class method can't access it

class Employee:

    company = "TCS"

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company


Employee.change_company("Infosys")  #class method must be called using the Class name

print(Employee.company)


# important point:
#  we can call the class method using the object ,but recoomended using the class name
    #    class Test:

    #         @classmethod
    #         def show(cls):
    #         print("Hello")


    #    obj = Test()
    #    obj.show()

# 2. we can call normal(instance) method using the class name but manually pass the object 
#          class Student:
#             def display(self):
#             print("Hello")
#          obj = Student()
#          Student.display(obj) #calling instance method by using the classname but passing the object
   
   # ====================================

#    What Is Static Method?

     # A static method:

     # does NOT use self
     # does NOT use cls
     # behaves like normal function inside class

     # Decorator used:
     # @staticmethod
# Static methods are used when:

# function does not need object data
# function does not need class data
# but function is logically related to class

class Math:
    msg="printing the addition value"
    @staticmethod
    def add(a, b):
        print(Math.msg) # can access the class variable using the class name
        return a + b


print(Math.add(5, 3))  #it is called using the class name

# Can Object Call Static Method?
# ✅ YES
# Example:
# obj = Math()
# obj.add()
#    works.

# But best practice:
# Math.add()

