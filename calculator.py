"""Simple command-line calculator."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def calculator():
    print("Simple Calculator")
    print("Operations: + - * /")
    while True:
        try:
            expr = input("Enter expression (e.g. 2 + 3) or 'q' to quit: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if expr.lower() in {"q", "quit", "exit"}:
            break

        parts = expr.split()
        if len(parts) != 3:
            print("Invalid format. Use: number operator number")
            continue

        try:
            a = float(parts[0])
            op = parts[1]
            b = float(parts[2])
        except ValueError:
            print("Invalid numbers.")
            continue

        try:
            if op == "+":
                result = add(a, b)
            elif op == "-":
                result = subtract(a, b)
            elif op == "*":
                result = multiply(a, b)
            elif op == "/":
                result = divide(a, b)
            else:
                print("Unknown operator.")
                continue
        except ValueError as e:
            print(e)
            continue

        # Show integer results without decimal point
        if result == int(result) and isinstance(result, float):
            result = int(result)
        print(f"= {result}")


if __name__ == "__main__":
    calculator()
