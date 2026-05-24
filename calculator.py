# Simple Command-Line Calculator

# Functions
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b


print("===== Python Calculator =====")

while True:
    try:
        # User Input
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter second number: "))

        # Operations
        if operator == "+":
            result = add(num1, num2)

        elif operator == "-":
            result = subtract(num1, num2)

        elif operator == "*":
            result = multiply(num1, num2)

        elif operator == "/":
            if num2 == 0:
                print("Error: Division by zero is not allowed.")
                continue
            result = divide(num1, num2)

        else:
            print("Invalid operator!")
            continue

        # Display Result using f-string
        print(f"Result: {num1} {operator} {num2} = {result}")

    except ValueError:
        print("Error: Please enter valid numbers.")

    # Repeat or Exit
    choice = input("Do you want to perform another calculation? (yes/no): ").lower()

    if choice != "yes":
        print("Calculator Closed.")
        break