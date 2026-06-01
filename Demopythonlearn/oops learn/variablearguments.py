class Circle:
    def __init__(self,*args):
        if(len(args)==0):
            self.__radius=1.0
            self.__color="blue"

        elif len(args)==1:
            self.__radius=args[0]
            self.__color="blue"
        elif len(args)==2:
            self.__radius=args[0]
            self.__color=args[1]
        else:
            raise ValueError("Too many arguments")
    def getRadius(self):
        return self.__radius
    def getcolor(self):
        return self.__color
    def __str__(self):
        return f"Circle[radius={self.__radius}, color={self.__color}]"

circle1=Circle()
print(circle1)

circle2=Circle(2.5)
print(circle2)

circle3=Circle(3,"blue")
print(circle3)
    