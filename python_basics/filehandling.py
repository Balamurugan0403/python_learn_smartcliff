# with open("invalidtest.txt","r") as newobj:
#     content=newobj.read()
# print(content)

# myobject=open("invalidtest.txt","w")
# length=myobject.write("Hey I have started using files in Python\n")
# print(length) #\n is single character


# myobject=open("invalidtest.txt","w")
# marks=58
# length=myobject.write(str(marks))
# print(length) #only string can be written in to the file

myobject=open("invalidtest.txt","w")
lines=["Hello everyone\n","Writing multiple strings\n"
,"This is the third line"]
length=myobject.writelines(lines)
print(length)
myobject.close()
myobject1=open("invalidtest.txt","r")
var=myobject1.read(10)
print(var)
myobject.close()

myobject2=open("invalidtest.txt","r")
print(myobject2.readline())
print(myobject2.readlines())
myobject2.close()

myobject3=open("invalidtest.txt","r")
d=myobject3.readlines()
for line in d:
    words=line.split()
    print(words)


myobject4=open("invalidtest.txt","r")
d=myobject4.readlines()
for line in d:
    words=line.splitlines()
    print(words)