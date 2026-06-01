odd=0
even=0
def oddevensum(n):
    global odd,even
    for i in range(n+1):
        if(i%2==1):
            odd=odd+i
        else:
            even=even+i
    print(f"The sum of odd numbers from 1 to {n} is {odd}")
    print(f"The sum of odd numbers from 1 to {n} is {even}")
    print("The absolute difference between the two sums is:",abs(odd-even))
number=int(input("Enter the range"))
oddevensum(number)