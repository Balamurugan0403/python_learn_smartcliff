try:
    fh = open("Demopythonlearn/validtest.txt", "w")
    try:
        fh.write("This ia my test file for exception handling")
    finally:
        print("going to close the file")
        fh.close()
except IOError:
    print("Error:cant find file to read data")
else:
    print("i will exceute when no exception ocuurs")
finally:
    print("i am always executing")
