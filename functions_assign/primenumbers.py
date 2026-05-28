def primenumbers(n):
    if n>1:
        for i in range(2,n):
            if n%i==0:
                return False
        return True
    return False
number=int(input("enter the number to find prime numbers between the range"))
for i in range(1,number+1):
    if primenumbers(i):
        print(i,end=" ")
