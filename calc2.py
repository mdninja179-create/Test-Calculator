def add(a, b):
    return a+b
def sub(a, b):
    return a-b
def multi(a, b):
    return a*b
def div(a, b):
    return a/b
try:
    num1 = float(input("Enter 1st number :"))
    num2 = float(input("Enter 2nd number :"))
    op = input("Choose Your operator, add/subtract/multiply/divide :")
    if op == "add":
        result = add(num1, num2)
        print(result)
    elif op == "subtract":
        result = sub(num1, num2)
        print(result)
    elif op == "multiply":
        result = multi(num1, num2)
        print(result)
    elif op == "divide":
        result = div(num1, num2)
        print(result)
    else:
        print("Invalid Input!")
except ValueError:
    print("Enter a valid number!")
except ZeroDivisionError:
    print("Cannot divide by zero!")