def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Error! Division by zero."
    else:
        return a / b

# Function to perform the chosen operation
def operation(op, num1, num2):
    if op == '+':
        return addition(num1, num2)
    elif op == '-':
        return subtraction(num1, num2)
    elif op == '*':
        return multiplication(num1, num2)
    elif op == '/':
        return division(num1, num2)
    else:
        return "Invalid operator!"

# Main function (loops until user exits)
def forEach():
    print("=== Simple Calculator ===")
    print("You can use +, -, *, / for operations.")
    print("Type 'exit' to stop the program.\n")

    while True:
        user_input = input("Enter calculation (example: 5 + 3 or 5+3): ")

        # Check if user wants to exit
        if user_input.lower() == "exit":
            print("Exiting calculator... Goodbye!")
            break

        try:
            # Handle both spaced and non-spaced inputs
            user_input = user_input.replace(" ", "")  # remove spaces

            # Find the operator position
            for op in ['+', '-', '*', '/']:
                if op in user_input:
                    num1, num2 = user_input.split(op)
                    num1 = float(num1)
                    num2 = float(num2)
                    result = operation(op, num1, num2)
                    print("Result:", result)
                    print()
                    break
            else:
                print("Invalid input! Please use +, -, *, or /.")
                print()

        except:
            print("Invalid input! Try again (example: 5 + 3 or 5+3)")
            print()

# Run the program
forEach()


