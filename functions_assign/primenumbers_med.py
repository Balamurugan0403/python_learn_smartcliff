def primenumbers(n):
    if n>1:
        for i in range(2,n):
            if n%i==0:
                return False
        return True
    return False
lower,higher=map(int,input().split(","))
if(lower<higher):
    for i in range(lower,higher+1):
        if primenumbers(i):
            print(i,end=" ")
else:
    print("Provide valid input ")