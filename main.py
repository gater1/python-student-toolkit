
def calculator():
    print("\n===== CALCULATOR =====")

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Choose an operation: ")

    if choice == "1":
        result = num1 + num2
    elif choice == "2":
        result = num1 - num2
    elif choice == "3":
        result = num1 * num2
    elif choice == "4":
        if num2 == 0:
            print("Cannot divide by zero.")
            return
        result = num1 / num2
    else:
        print("Invalid choice.")
        return

    print("Result:", round(result, 2))


def temperature_converter():
    print("\n===== TEMPERATURE CONVERTER =====")

    celsius = float(input("Enter temperature in Celsius: "))

    fahrenheit = (celsius * 9/5) + 32

    print("Temperature in Fahrenheit:", round(fahrenheit, 2))


def main():
    print("==============================")
    print("     PYTHON STUDENT TOOLKIT")
    print("==============================")

    print("1. Calculator")
    print("2. Temperature Converter")
    print("3. Number Guessing Game")
    print("4. Exit")


if __name__ == "__main__":
    main()