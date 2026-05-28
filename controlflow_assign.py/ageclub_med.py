age=int(input())
if(age>=0):
    if(age==0 and age<=10):
        print("Cartoon Club")
    elif(age>10 and age<=20):
        print("Teens Club")
    else:
        print("Not Allowed")
else:
    print(" Invalid Age")