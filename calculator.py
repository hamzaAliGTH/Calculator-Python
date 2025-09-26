operator = input("Enter the operator: ")

if (operator == "+"):
    num1 = int(input("Enter number 1: "))
    num2 = int(input("Enter number 2: "))
    add = num1 + num2 
    print(add)
elif operator == "-":
    num1 = int(input("Enter number 1: "))
    num2 = int(input("Enter number 2: "))
    add = num1 - num2 
    print(add)
elif operator == "*":
    num1 = int(input("Enter number 1: "))
    num2 = int(input("Enter number 2: "))
    add = num1 * num2 
    print(add)
elif operator == "/":
    num1 = int(input("Enter number 1: "))
    num2 = int(input("Enter number 2: "))
    add = num1 / num2 
    print(add)
elif operator == "%":
    num1 = int(input("Enter number 1: "))
    num2 = int(input("Enter number 2: "))
    add = num1 % num2 
    print(add)
else:
    print("Ener a valid operator")