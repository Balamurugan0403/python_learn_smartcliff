number=int(input())
if number == 1:
    a, b = map(float, input().split(","))
    print(a + b)
elif number == 2:
    a, b = map(int, input().split(","))
    print(a * b)
elif number == 3:
    a, b = input().split(",")
    print(a.strip() + b.strip())    
    print()                                    