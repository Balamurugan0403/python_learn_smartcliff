class MyClass:
    x=5
    def display():
        print("welcome")
    def display1(self):
        print("welcome")
    def display2(self,name):
        print("welocme")
obj1=MyClass()
obj2=MyClass()
print(MyClass)
print(obj1)
print(obj2)
print(obj1.display)
print(obj1.x)
obj1.display1("hello")
obj2.display2("ram")

