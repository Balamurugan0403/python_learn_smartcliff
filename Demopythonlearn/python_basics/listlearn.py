li=list() #create a list using constructor
word="random"
print(len(li))
li=list(word)
print(li)
print(len(li))
del li[3]
print(li)
del li
# print(li)
colours=['blue','red','green','orange','yellow']
for i in range(len(colours)-1):
    print(colours[i])
colours.sort()
print(colours)
colours.sort(reverse=True)
print(colours)
t=[1,2,3,4,5]
t1=t.copy()
t1[0]=10
print(t)
print(t1)