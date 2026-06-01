myobject=open("practicetest.txt","w")
# line1=input()
# myobject.write(line1+"\n")
# line2=input()
# myobject.write(line2+"\n")
# line3=input()
# myobject.write(line3+"\n")
line=""
while(line!="-1"):
    line=input()
    if(line != "-1"):
        myobject.write(line + "\n")
myobject.close()

my_obj=open("practicetest.txt","r")
lines=my_obj.readlines()
print(lines)
for str in lines:
    words=str.splitlines()
    print(words)
my_obj.close()


