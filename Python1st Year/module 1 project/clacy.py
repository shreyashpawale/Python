first = float(input("Enter the first number: "))
operator = input("Enter an operation (+, -, *, /): ")
second = float(input("Enter the second number: "))

if operator == "+":
    result = first + second
elif operator == "-":
    result = first - second
elif operator == "*":
    result = first * second
elif operator == "/":
    if second == 0:
        result = None
        print("Cannot divide by zero.")
    else:
        result = first / second
else:
    result = None
    print("Invalid operation.")

if result is not None:
    print("Result:", result)