myobject = open("invalidtest.txt", "w+")
lines = [
    "Hello everyone\n","Writing multiple strings\n",
    "This is the third line"]
myobject.writelines(lines)
print("Current position:", myobject.tell())
myobject.seek(0)
print("After seek position:", myobject.tell())
myobject.seek(12)
print("seek position:",myobject.tell())
content = myobject.read()
print(content)
myobject.close()