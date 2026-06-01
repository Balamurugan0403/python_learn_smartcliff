# try:
#     num=int(input("enter a positive integer:"))
#     if(num<=0):
#         raise ValueError("This is a negative number")
# except ValueError as e:
#     print(e)
# print("i am succesfully handled")

try:
    num=int(input("enter a positive integer:"))
    if(num<=0):
       print("negative number")
except ValueError as e:
    print(e)
print("i am succesfully handled")