class Subject:
    def printmethod(self):
        print("Hello world")
    def subname(self,name):
        self.name=name
        print("subject name:",name)
s1=Subject()
s1.name="gayle"
s1.printmethod()
s1.subname("EVS")