# listA=[]
# n=int(input("Enter the number of elements"))
# for i in range(n):
#     print("Enter the element no-{}".format(i+1))
#     element=int(input())
#     listA.append(element)
# print("the list is",listA)

# listA=[]
# listA=input("Enter the list elements separated by comma:").split(',')
# print("The entered lists is",listA)

# listA=list(map(int,input("Enter the values of lists by comma: ").split(',')))
# print(listA)

#list comprehension
# listA=[x**2 for x in range(1,11)]
# print(listA)

# listA = eval("[x**2 for x in range(1, 11)]")
# print(listA)


# def increment(list2):
#     for i in range(0,len(list2)):
#         list2[i]+=5
#     print("Rferece if list inside function",id(list2))
# list1=[10,20,30,40,50]
# print("Reference of list",id(list1))
# print("list before calling")
# print(list1)
# increment(list1)
# print("the list after function call")
# print(list1)


def increment(list2):
    list2=[43,2,54,23,12]
    for i in range(0,len(list2)):
        list2[i]+=5
    print("Rferece if list inside function",id(list2))
list1=[10,20,30,40,50]
print("Reference of list",id(list1))
print("the list inside the functionafter assignments is:")
print("list before calling")
print(list1)
increment(list1)
print("the list after function call")
print(list1)
