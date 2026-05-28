# num=2
# def add(num):
#     num=num+2
#     print("the addition",num)
# add(num)
# print("the num is",num)



# num=2
# def add():
#     num=num+2
#     print("the addition",num)
# add()
# print("the num is",num)    causes unbound local error


num=2
def add():
    global num
    num=num+2
    print("the addition",num)
add()
print("the num is",num)

