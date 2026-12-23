def calculator():
    print("=" * 35)
    print("       Python Calculator 🧮        ")
    print("=" * 35)
    print("Available operations:")
    print("  +  (Addition)")
    print("  -  (Subtraction)")
    print("  *  (Multiplication)")
    print("  /  (Division)")
    print("  ** (Exponent / Power)")
    print("  %  (Modulo / Remainder)")
    print("Type 'q' at any time to quit.")
    print("-" * 35)

    while True:
        op = input("\nChoose operation (+, -, *, /, **, %) or 'q' to quit: ").strip()

        if op.lower() == 'q':
            print("Calculator closed. Goodbye!")
            break

        if op not in ['+', '-', '*', '/', '**', '%']:
            print("Error: Invalid operation. Please try again.")
            continue

        try:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
        except ValueError:
            print("Error: Please enter valid numbers only.")
            continue

        if op == '+':
            result = num1 + num2
        elif op == '-':
            result = num1 - num2
        elif op == '*':
            result = num1 * num2
        elif op == '/':
            if num2 == 0:
                print("Error: Division by zero is not allowed!")
                continue
            result = num1 / num2
        elif op == '**':
            result = num1 ** num2
        elif op == '%':
            if num2 == 0:
                print("Error: Modulo by zero is not allowed!")
                continue
            result = num1 % num2

        print(f"Result: {num1} {op} {num2} = {result}")

if __name__ == "__main__":
    calculator()
