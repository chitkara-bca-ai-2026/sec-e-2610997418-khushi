import math

history = []

def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Division by zero not allowed"
    return a / b

def modulus(a, b):
    if b == 0:
        return "Modulus by zero not allowed"
    return a % b

def power(a, b):
    return a ** b

def square_root(a):
    if a < 0:
        return "Invalid input"
    return math.sqrt(a)

def show_history():
    if len(history) == 0:
        print("No calculations performed yet")
    else:
        for item in history:
            print(item)

def calculator():
    while True:
        print("\n1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Modulus")
        print("6. Power")
        print("7. Square Root")
        print("8. History")
        print("9. Exit")

        choice = input("Enter choice: ")

        if choice == "9":
            print("Thank you!")
            break

        elif choice == "8":
            show_history()
            continue

        elif choice in ("1", "2", "3", "4", "5", "6", "7"):
            try:
                a = float(input("Enter first number: "))

                if choice == "7":
                    result = square_root(a)
                    operation = f"sqrt({a}) = {result}"

                else:
                    b = float(input("Enter second number: "))

                    if choice == "1":
                        result = addition(a, b)
                        operation = f"{a} + {b} = {result}"

                    elif choice == "2":
                        result = subtraction(a, b)
                        operation = f"{a} - {b} = {result}"

                    elif choice == "3":
                        result = multiplication(a, b)
                        operation = f"{a} * {b} = {result}"

                    elif choice == "4":
                        result = division(a, b)
                        operation = f"{a} / {b} = {result}"

                    elif choice == "5":
                        result = modulus(a, b)
                        operation = f"{a} % {b} = {result}"

                    elif choice == "6":
                        result = power(a, b)
                        operation = f"{a} ** {b} = {result}"

                print("Result:", result)

                if isinstance(result, (int, float)):
                    history.append(operation)

            except ValueError:
                print("Please enter valid numbers")

        else:
            print("Invalid choice")

calculator()