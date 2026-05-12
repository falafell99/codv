"""
Level 1 - Task 1: Simple Calculator
------------------------------------
A basic calculator that performs addition, subtraction,
multiplication, and division on two user-provided numbers.
"""


# --- Arithmetic operation functions ---

def add(a, b):
    """Return the sum of a and b."""
    return a + b


def subtract(a, b):
    """Return the difference of a and b."""
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def divide(a, b):
    """
    Return the quotient of a divided by b.
    Raises a ValueError if the user tries to divide by zero.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b


# --- Display menu to the user ---

def show_menu():
    print("\n===== Simple Calculator =====")
    print("Select operation:")
    print("  1. Addition       (+)")
    print("  2. Subtraction    (-)")
    print("  3. Multiplication (*)")
    print("  4. Division       (/)")
    print("  5. Quit")


# --- Main program loop ---

def main():
    print("Welcome to the Simple Calculator!")

    while True:
        show_menu()

        choice = input("\nEnter choice (1-5): ").strip()

        # Exit condition
        if choice == "5":
            print("Goodbye!")
            break

        # Validate operation choice
        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice. Please enter a number between 1 and 5.")
            continue

        # Get the two numbers from the user
        try:
            num1 = float(input("Enter first number:  "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        # Perform the selected operation
        try:
            if choice == "1":
                result = add(num1, num2)
                op_symbol = "+"
            elif choice == "2":
                result = subtract(num1, num2)
                op_symbol = "-"
            elif choice == "3":
                result = multiply(num1, num2)
                op_symbol = "*"
            elif choice == "4":
                result = divide(num1, num2)
                op_symbol = "/"

            # Display the result
            print(f"\nResult: {num1} {op_symbol} {num2} = {result}")

        except ValueError as e:
            # Catch and display division-by-zero errors
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
