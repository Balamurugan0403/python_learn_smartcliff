#constructor inheritance
#child class inherit or use the parent class constructor if not in child
# class Parent:
#     def __init__(self):
#         print("Parent constructor")
# class Child(Parent):
#     pass
# obj=Child()

#if child class has contructor it will use it first
# class Parent:
#     def __init__(self):
#         print("Parent constructor")
# class Child(Parent):
#     def __init__(self):
#         print("child class constructor") 
# obj=Child()

# if want to use the parent class constructor even if it has child contructor use super() keyword

# class Parent:
#     def __init__(self):
#         print("Parent constructor")
# class Child(Parent):
#     def __init__(self):
#         super().__init__() # first here the parent class contructor runs first and then child prints
#         print("child class constructor") 
# obj=Child()


#inheritance types
  # single inheritance
# class Vehicle:
#     def wheels(self):
#         print("Usually has four wheels")
# class Bike(Vehicle):
#     def wheels(self):
#         print("Bike has two wheels")
# b=Bike()
# b.wheels()

    # multilevel inheritance
class Ninetees:
    def status(self):
        print("love within themselves")
class TwoK(Ninetees):
    def status(self):
        print("One side love")
class genz(TwoK):
    def status(self):
        print("double side")
obj=genz()
obj.status()

#Hierarchical Inheritance
# class Vehicle:
#     def wheels(self):
#         print("Usually has four wheels")
# class Car(Vehicle):
#     def wheels(self):
#         print("four wheelers")
# class Bike(Vehicle):
#     def wheels(self):
#         print("two wheels")
# b=Bike()
# b.wheels()


# multiple inheritance
class Cock:
    def product(self):
        print("it usually crocks")
class Hen:
    def product(self):
        print("it lay eggs")
class Chick(Cock,Hen):
    def product(self):
        #Hen.product(self) if hen wants to print first
        #print(Hen.mro()) it does not execute hen first it only shows mro
        super().product()
        print("it can eat up small worms")
c=Chick()   
c.product()
print(Chick.mro())

#Polymorphism
# Poly = many
# Morph = forms

# Meaning:
# same method name behaves differently

# | Type               | Meaning                   |
# | ------------------ | ------------------------- |
# | Method Overriding  | runtime polymorphism      |
# | Method Overloading | simulated in Python       |
# | Duck Typing        | Python-style polymorphism |


# Runtime Polymorphism (Overriding)

class Animal:

    def sound(self):
        print("Animal sound")


class Dog(Animal):

    def sound(self):
        print("Dog barks")


d = Dog()

d.sound()


# Duck Typing

# What Is Duck Typing?

# Python does NOT care:

# * what class object belongs to
# * whether inheritance exists

# Python only checks:
# "Does object have required method/behavior?"

# This concept is called:
# Duck Typing

class Duck:
    def speak(self):
        print("Quack Quack")

class Human:
    def speak(self):
        print("Hello")

def call(obj):
    obj.speak()

d = Duck()
h = Human()

call(d)
call(h)

# Inside:
# call(obj)

# Python NEVER checks:
# isinstance(obj, Duck)

# or:
# isinstance(obj, Human)

# Python only checks:
# Does obj contain speak() method?

# If YES → works.

class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

class Cow:
    def sound(self):
        print("Moo")

def animal_sound(animal):
    animal.sound()

animal_sound(Dog())
animal_sound(Cat())
animal_sound(Cow())

# Duck typing does NOT require inheritance.

# Example:

class A:
    def show(self): 
        pass

class B:
    def show(self):
        pass

# Still works.

# What Happens If Method Missing?

# class Person:
#     pass

# call(Person())

# Error:
# AttributeError



# Method Overloading

# Python stores:
# only latest method definition

# Example:

# class Test:
# def add(self, a):
#     print(a)

# def add(self, a, b):
#     print(a + b)

# What Happens?

# Second method overwrites first method.

# So:

# t = Test()

# t.add(2)

# Error:
# missing 1 required positional argument

# Then How Python Simulates Overloading?

# Using:

# * default arguments
# * *args

# Method Overloading Using Default Arguments

# class Math:

#     def add(self, a, b=0, c=0):
#         print(a + b + c)
# m = Math()

# m.add(2)
# m.add(2, 3)
# m.add(2, 3, 4)

# Output:
# 2
# 5
# 9

# Method Overloading Using *args

# Very common in Python.

class Math:

    def add(self, *numbers):
        print(numbers[0]) # we can access index of tuple but if index 1 or greater it shows index error because
                          #  if function with one argument comes it will index is less (ex: m.add(2,3))
        print(sum(numbers))
m = Math()

m.add(2)
m.add(2, 3)
m.add(2, 3, 4)

# Output:
# 2
# 5
# 9

# What Is *args?

# Collects multiple arguments into:
# tuple

# Internal Understanding

m.add(2,3,4)

# internally:

numbers = (2,3,4)
