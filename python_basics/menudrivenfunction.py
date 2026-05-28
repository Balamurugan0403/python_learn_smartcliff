def circlearea(radius):
    area=3.14*radius*radius
    print("Area of the circle is: ",area)
def rectanglearea(length,breadth):
    area=length*breadth
    print("Area of the rectangle is: ",area)
def squarearea(side):
    area=side*side
    print("Area of the square is: ",area)
def trainglearea(base,height):
    area=0.5*base*height
    print("Area of the triangle is: ",area)
while True:
    print("Menu:")
    print("1.area of circle")
    print("2.area of reactangle")
    print("3.area of square")
    print("4.area of triangle")
    print("5.exit")
    choice=int(input("Enter your choice: "))
    if(choice==1):
        radius=float(input("Enter the radius of the circle: "))
        circlearea(radius)
    elif(choice==2):
        length=float(input("Enter the length of the rectangle: "))
        breadth=float(input("Enter the breadth of the rectangle: "))
        rectanglearea(length,breadth)
    elif(choice==3):
        side=float(input("Enter the side of the square: "))
        squarearea(side)
    elif(choice==4):
        base=float(input("Enter the base of the triangle: "))
        height=float(input("Enter the height of the triangle: "))
        trainglearea(base,height)
    elif(choice==5):
        break
    else:
        print("Wrong Choice")
        