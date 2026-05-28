# try:
#     a=int(input())
#     b=int(input())
#     c=a/b
#     print(c)
# except(ZeroDivisionError):
#     print("cant divide by zero")
# print("finally executed")


# try:
#     a=int(input())
#     b=int(input())
#     c=a/b
#     print(c)
# except(ZeroDivisionError):
#     print("cant divide by zero")
# else:
#     print("finally executed")


# try:
#     a=int(input())
#     b=int(input())
#     c=a/b
#     print(c)
# except NameError:
#     print("this is name error")
# except(Exception):
#     print(Exception)

# else:
#     print("finally executed")

try:
    a=int(input())
    b=int(input())
    c=a/b
    print(c)
except NameError:
    print("this is name error")
except(Exception):
    print(Exception)

else:
    print("finally executed")
finally:
    print("alwasys exceuted")