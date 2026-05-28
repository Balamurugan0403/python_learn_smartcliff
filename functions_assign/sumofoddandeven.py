odd=0
even=0
def oddevensum(n):
    global odd,even
    for i in range(n+1):
        if(i%2==1):
            odd=odd+i
        else:
            even=even+i
    print("sum of odd numbers: ",odd)
    print("sum of even numbers: ",even)
number=int(input("Enter the range to find odd and even sum: "))
oddevensum(number)