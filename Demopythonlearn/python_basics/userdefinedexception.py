class ValueTooSmallError(Exception):
    """Raised when the input value is too small"""   # create custom exception class but first inherit the Exception class
    pass
class ValueTooLargeError(Exception):
    """Raised when the input value is too large"""
    pass

number=10
while True:
    try:
        num=int(input("Enter a number"))
        if num<number:
            raise ValueTooSmallError
        elif num>number:
            raise ValueTooLargeError
        break
    except ValueTooSmallError:
        print("this value is too small,try again!")
    except ValueTooLargeError:
        print("tHIS value is too large")
print("congratulations !! you guessed corrctly")