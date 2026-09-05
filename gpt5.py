import math

def calculator():
    print("Welcome to the Basic Scientific Calculator!")
    print("Operations: +, -, *, /, sin, cos, tan, log, sqrt, pow, exit")

    while True:
        op = input("\nEnter operation: ").strip().lower()

        if op == "exit":
            print("Goodbye! Stay sharp with your math muscles 🧮💪")
            break

        # Binary operations
        if op in ["+", "-", "*", "/", "pow"]:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                
                if op == "+":
                    result = num1 + num2
                elif op == "-":
                    result = num1 - num2
                elif op == "*":
                    result = num1 * num2
                elif op == "/":
                    if num2 == 0:
                        print("Error: Division by zero is like splitting by infinity… forbidden in math and sorcery alike!")
                        continue
                    result = num1 / num2
                elif op == "pow":
                    result = math.pow(num1, num2)

                print("Result:", result)
            except ValueError:
                print("Invalid input, please enter numeric values.")

        # Unary operations
        elif op in ["sin", "cos", "tan", "log", "sqrt"]:
            try:
                num = float(input("Enter number: "))

                if op == "sin":
                    result = math.sin(math.radians(num))
                elif op == "cos":
                    result = math.cos(math.radians(num))
                elif op == "tan":
                    result = math.tan(math.radians(num))
                elif op == "log":
                    if num <= 0:
                        print("Error: Logarithm of non-positive numbers? That’s illegal in math court 📜")
                        continue
                    result = math.log10(num)
                elif op == "sqrt":
                    if num < 0:
                        print("Error: Square root of a negative? We’d need imaginary friends for that 👻")
                        continue
                    result = math.sqrt(num)

                print("Result:", result)
            except ValueError:
                print("Invalid input, please enter a numeric value.")
        else:
            print("Unknown operation. Try again!")

if __name__ == "__main__":
    calculator()