class MyClass:

    def __init__(self, name):
        self.name = name

    def __init__(self,name,age):
        self.name=name
        self.age=age

    def say_hi(self):
        print("hello, my name is", self.name)
        print("hello",name,"age",age)

obj = MyClass("fry")
obj1=MyClass("ram","34")
obj1.say_hi()

# #
# class MyClass:

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def say_hi(self):
#         print("hello, my name is", self.name)
#         print("hello", self.name, "age", self.age)

# obj1 = MyClass("ram", 34)

# obj1.say_hi()
#