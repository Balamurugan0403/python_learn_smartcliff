# class Student:
#     def __init__(self):
#         self.name="shon" #public
#         self.__age=39 #private
#         self._dept='CSE'
# obj=Student()
# print(obj.name)
# print(obj._dept)
# print(obj.__age) 


# class Student:
#     def __init__(self):
#         self._name="Python"
#     def _funName(self):
#         return "methodHere"
# class Subject(Student):
#     pass
# obj=Student()
# obj1=Subject()
# print(obj._name)
# print(obj._funName())
# print(obj1._name)
# print(obj1._funName())

class Student:
    def __init__(self,name,age):
        self.name="shon" #public
        self.__age=age #private
    def get_age(self):
        return self.__age
    def set_age(self,age):
        self.__age=age
stud=Student('mary',24)
print('Name:',stud.name,stud.get_age())
stud.set_age(16)
print('Name:',stud.name,stud.get_age())

