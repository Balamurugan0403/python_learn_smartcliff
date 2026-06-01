def convert(n):
    li=list()
    while n>0:
        digit=n%10
        n=n//10
        num_dict={0:'zero',1:'one',2:'two',3:'three',4:'four',5:'five',6:'six',7:'seven',8:'eight',9:'nine'}
        li.append(num_dict[digit])
    print(li)
number=int(input())
convert(number)
