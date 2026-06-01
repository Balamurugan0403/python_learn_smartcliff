def add(num1,num2,num3):
    out=(num1*num2)+num3
    return out
num1=4
num2=6
num3=8
# result=add(num1,num2) # type error
# print(result)
result2=add(num1,63.7,num3)
print(result2)
result3=add(num1,"run","fast")
print(result3)

#default arguments
# def add_mul(num1,num2,num3=4):
#     out=(num1+num2)*num3
#     return out
# val1=int(input())
# val2=int(input())
# result=add_mul(val1,val2)
# print(result)

# def add_mul(num1=3,num2,num3): # shows error that non default paramters follows default paramters
#     out=(num1+num2)*num3
#     return out
# val1=int(input())
# val2=int(input())
# val3=int(input())
# result=add_mul(val1,val2,val3)
# print(result)

#keyword arguments
# def message(name,msg):
#     print(name,msg)
# message(name="Jonas",msg="welcome")
# message("ani","welcome")
# message(msg="welcome ",name="Jeni")
# message("john",12)
# message(msg=23,name=21)
# message("jon",msg="job done")
#positional  keyword default

def message1(name,mes2,msg="jeni"):
    print(name,msg)
message1(name="Jonas",msg="welcome",mes2=8)  #first priority | positional -> keyword --> default 

# def emplyees(*names):  #arguments get wrapped up to tuple
#     for emp in names:
#         print("hello",emp,"Have a goode day" )
# emplyees("jon","mary","Heba","sena")