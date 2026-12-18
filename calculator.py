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


def get_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Please enter a valid number!")


def main():
    while True:
        print("\n1. Add  2. Subtract  3. Multiply  4. Divide  5. Quit")

        choice = input("Choose: ")

        if choice == "5":
            print("Bye!")
            break

        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice")
            continue

        a = get_number("First number: ")
        b = get_number("Second number: ")

        try:
            if choice == "1":
                result = add(a, b)

            elif choice == "2":
                result = subtract(a, b)

            elif choice == "3":
                result = multiply(a, b)

            elif choice == "4":
                result = divide(a, b)

            print("Result:", result)

        except ValueError as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
        

