def operations():

    x = ""
    while not x.isnumeric():
      x = input("Enter the first number:")
    x = int(x)
    y = ""
    while not y.isnumeric():
     y = input("Enter the second number:")
    y = int(y)
    operation = ""
    while operation not in ("+", "-", "*", "/", "^"):
     operation = input("Enter the operation (+, -, *, /, ^): ")

    result = 0

    if operation == "+":
     result = x + y

    elif operation == "-":
     result = x - y

    elif operation == "*":
     result = x * y

    elif operation == "/":
     result = x / y

    elif operation == "^" :
     result = 1
    for _ in range(y):
        result *= x   

    print("Result=",result)    
operations()