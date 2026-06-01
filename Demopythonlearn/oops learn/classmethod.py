class Circle:
    def __init__(self,radius=1.0,color="blue"):
        self.radius=radius
        self.color=color
    @classmethod
    def withradius(cls,radius):
        return cls(radius)
    @classmethod
    def witharadiusandcolor(cls,radius,color):
        return cls(radius,color)
    def getradius(self):
        return self.radius
    def getcolor(self):
        return self.color
    
circle1=Circle.getcolor()
print(circle1)