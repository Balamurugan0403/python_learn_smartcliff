classes,attendance=map(int,input().split(","))
percent=int((attendance/classes)*100)
if(percent<75):
    medical=input("Y or N:")
    if(medical=='Y'):
        print(percent,"% Allowed")
    else:
        print(percent,"% Not Allowed")
else:
    print(percent,"% Allowed")