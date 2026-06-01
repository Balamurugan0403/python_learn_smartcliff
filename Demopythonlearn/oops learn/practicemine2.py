# Encapsulation :

# hiding data and controlling access
# and in Python this is mainly achieved using:
# private variables (__name)
# getter methods
# setter methods

# class Student:
#     def __init__(self):
#         self.__name="rohan"
#     def set_name(self,name):
#         self.__name=name
#     def get_name(self):
#         print(self.__name)
#     # or
#     # def get_name(self):
#     #     return self.__name
# s1=Student()
# s1.set_name("Nanie")
# s1.get_name()

# What Happens Internally?
# Private Variable
# self.__name
# Python internally changes it to:
# self._Student__name
# This is called:
# name mangling means ,if we use __name it converts to self._Student__name because to avoid the direct access

# we can also encpsulation for method also :
    
# class Car:
#     def __speed(self):
#         print("speed of the car 150km/hr")
#     def getspeed(self):
#         return self.__speed()
# c=Car()
# c.getspeed()


# You learned:
# s1.display()
# internally:
# Student.display(s1)
# So:
# self = s1

# Now:
# self.__speed()  beacuse here self is current object like c in above code
# internally becomes:
# Car.__speed(self)
# (technically after name mangling)
# Car._Car__speed(self)


# | Type      | Syntax   | Access                  |
# | --------- | -------- | ----------------------- |
# | Public    | name     | anywhere                |
# | Protected | _name    | inside class & subclass |
# | Private   | __name   | inside class only       |


# Encapsulation Means
# Hiding data + controlling accessx

# This can involve:

# private members
# protected members
# public methods
# getters/setters

# Why People Mostly Connect It With Private?
# Because private members help in:
# data hiding

# protected members are useful, get into when during the inheritance
# They are meant for:

# internal class use
# child/subclass use

class Vehicle:
    def __init__(self):
        self._name="tina"
class Car(Vehicle):
    def get_name(self):
        return self._name
v1=Car()
print(v1.get_name())

# Outside access of protected members is technically allowed in Python, but usually not recommended.
# class Employee:

#     def __init__(self):
#         self._salary = 50000


# e1 = Employee()

# print(e1._salary) //like this valid but not recommend

