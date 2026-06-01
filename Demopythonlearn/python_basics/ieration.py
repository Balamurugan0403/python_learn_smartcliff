num=int(input())
if num>=0:
    fact=1
    i=1
    while i<=num:
        fact = fact*i
        i=i+1
print("Factorial: ", fact)
