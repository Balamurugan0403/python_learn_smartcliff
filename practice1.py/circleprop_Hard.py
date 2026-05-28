radius=float(input("Enter the radius of the circle: "))
angle=float(input("Enter the angle in degrees (for sector area): "))
pi=3.141592653589793
print("Radius:", radius)
print("Diameter:", 2*radius)
print("Circumference:", 2*pi*radius)
print(f"Sector Area for {angle} degrees:", (pi*radius*radius)*(angle/360))
print(f"Arc Length for {angle} degrees:", (2*pi*radius)*(angle/360))