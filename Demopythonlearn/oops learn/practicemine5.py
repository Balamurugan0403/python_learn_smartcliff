
class Student:
    try:
        x = int("abc")
    except ZeroDivisionError:
        print("Divide error")
    except ValueError:
        print("Value error")


# Raising your own exception
age = -5

if age < 0:
    raise ValueError("Age cannot be negative")