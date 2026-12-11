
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
        if y == 0:
            result = "Error"

        else:
            result = x / y

    elif operation == "^":
        result = 1
        for _ in range(y):
            result *= x
    if result == "Error":
        print(result)
    else:
        print("Result=", result)
    file = open("history.txt", "w")
    file.write(f"{result}\n")


operations()


def cont():

    while True:
        c = ""
        while not c.isnumeric():
            c = input("Enter 1 to close the program or any other intger to continue: ")
        c = int(c)
        if c == 1:
            print("Closing program.")
            break
        file = open("history.txt", "r")
        print("last answer = "+file.read())
        operations()


cont()
