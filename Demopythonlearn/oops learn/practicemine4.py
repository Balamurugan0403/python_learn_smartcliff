# Magic methods /Dander methods 
# it represents as __methodname__

# but it should be call correctly using the object ex: __str__ called using noraml print(s)
#                                                      __len__ called using print(len(s))
# These methods allow objects to behave like:

# strings
# numbers
# lists
# operators

# They give special behavior to objects.
# without using the 
class Student:
    pass

s1 = Student()

print(s1)
#with magic method
class Student:

    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Student name is {self.name}"


s1 = Student("Bala")
print(s1)

class Team:
    def __init__(self):
        self.members = ["A", "B", "C"]

    def __len__(self):
        return len(self.members)
t = Team()
print(len(t))

class Multiply:
    def __init__(self,value):
        self.value=value
    def __mul__(self,other):
        return self.value * other.value  # self=n1 other=n2
n1=Multiply(12)
n2=Multiply(4)
print(n1*n2)

class Operator:
    def __init__(self,value):
        self.value=value
    def __gt__(self,other):
        return self.value > other.value
n1=Operator(34)
n2=Operator(23)
print(n1>n2)

# | Method     | Purpose               |
# | ---------- | --------------------- |
# | `__init__` | constructor           |
# | `__str__`  | string representation |
# | `__len__`  | length                |
# | `__add__`  | + operator            |
# | `__sub__`  | - operator            |
# | `__mul__`  | * operator            |
# | `__gt__`   | > operator            |
# | `__lt__`   | < operator            |
# | `__eq__`   | == operator           |


# from abc import ABC, abstractmethod
# means from abc module we importing ABC for to make the normal class into abstarct class and 
# abstractmethod to make the normal method to abstarct method
# 1. ABC

# 👉 Used to make a class abstract
# But important detail:

# It does NOT automatically make a class abstract
# It becomes abstract only when you inherit it + use abstract methods

# class Animal(ABC):
#     pass
# Now Animal is an abstract base class.
    
# 2. abstractmethod

# 👉 Used to make a method abstract

# Meaning:

# Method has no implementation OR incomplete implementation
# Child class MUST override it

# Example:

# class Animal(ABC):

#     @abstractmethod
#     def sound(self):
#         pass


#but it must abstractmethod must be always override by child class if not it shows type error
from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass
class Dog(Animal):
    pass

d = Dog()  #type error



# we can also do like this
class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):
    pass


class Puppy(Dog):

    def sound(self):
        print("Bark")