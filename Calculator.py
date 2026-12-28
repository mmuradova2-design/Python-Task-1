print("Welcome to Calculator!")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

operation = input("Choose operation (+, -, *, /): ")

if operation == "+":
    print("Answer:", a + b)
elif operation == "-":
    print("Answer:", a - b)
elif operation == "*":
    print("Answer:", a * b)
elif operation == "/":
    if b != 0:
        print("Answer:", a / b)
    else:
        print("Cannot divide by zero!")
else:
    print("Invalid operation!")
