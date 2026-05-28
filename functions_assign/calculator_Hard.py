def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def callback(operation, operand1, operand2):
    result = operation(operand1, operand2)
    return result
number1=int(input())
number2=int(input())
print("Add:", callback(add,number1,number2))
print("Subtract:", callback(subtract, number1, number2))
print("Multiply:", callback(multiply,number1,number2))