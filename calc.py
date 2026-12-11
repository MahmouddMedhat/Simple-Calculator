#showing last result that have been saved
file = open("history.txt", "r")
print("last answer = "+file.read())

#operations function (scanning the 2 vales, scan the operation required and saving the result to txt file)
def operations():
    x = ""
    while not (x.isnumeric()  or x == "ans"):
        x = input("Enter the first number:")
    if x == "ans":
                file = open("history.txt", "r")
                x = file.read()      
        
    x = float(x)
    y = ""
    while not (y.isnumeric() or y == "ans"):
        y = input("Enter the second number:")
    if y == "ans":
                    file = open("history.txt", "r")
                    y = file.read()    
    y = float(y)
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

#using prog multiple times within the same run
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
