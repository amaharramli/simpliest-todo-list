"""Simple calculator with addition, subtraction, multiplication, and division."""


def add(x, y):
    """Return the sum of x and y."""
    return x + y


def subtract(x, y):
    """Return the difference of x and y."""
    return x - y


def multiply(x, y):
    """Return the product of x and y."""
    return x * y


def divide(x, y):
    """Return the quotient of x and y. Raises ValueError if y is zero."""
    if y == 0:
        raise ValueError("Cannot divide by zero")
    return x / y


def main():
    print("Simple Calculator")
    print("Select operation:")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Exit")

    while True:
        choice = input("\nEnter choice (1/2/3/4/5): ").strip()

        if choice == "5":
            print("Goodbye!")
            break

        if choice in {"1", "2", "3", "4"}:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid number input. Please enter numeric values.")
                continue

            if choice == "1":
                result = add(num1, num2)
                print(f"{num1} + {num2} = {result}")
            elif choice == "2":
                result = subtract(num1, num2)
                print(f"{num1} - {num2} = {result}")
            elif choice == "3":
                result = multiply(num1, num2)
                print(f"{num1} * {num2} = {result}")
            elif choice == "4":
                try:
                    result = divide(num1, num2)
                    print(f"{num1} / {num2} = {result}")
                except ValueError as e:
                    print(e)
        else:
            print("Invalid choice. Please select 1, 2, 3, 4, or 5.")


if __name__ == "__main__":
    main()