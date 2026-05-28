name,items=input().split(",")
items=int(items)
if(items<10):
    cost=12*items
elif(items>=10 and items<100):
    cost=10*items
else:
    cost=7*items
print(name,cost)