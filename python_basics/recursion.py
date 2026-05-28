def factorial(number):
    if number==0:
        return 1
    else:
        return number*factorial(number-1)
    
fact=factorial(7)
print(fact)