class num:
    def __init__(self):
        self.c=20
        self.d=10
class add(num):
    def findsum(self):
        self.e=self.c+self.d
        print("Sum is :",self.e)
class sub(num):
     def findsum(self):
        self.e=self.c-self.d
        print("diff is :",self.e)

obj1 = add()
obj1.findsum()

obj2 = sub()
obj2.findsum()