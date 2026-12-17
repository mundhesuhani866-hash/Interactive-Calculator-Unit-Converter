
def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def calculator():
    print("\n--- Basic Calculator ---")
    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")

    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    while True:
        choice = input("Choose operation (1-4): ")

        if choice in ["1", "2", "3", "4"]:
            break
        print("Invalid choice! Enter between 1 and 4.")

    if choice == "1":
        result = num1 + num2
    elif choice == "2":
        result = num1 - num2
    elif choice == "3":
        result = num1 * num2
    elif choice == "4":
        if num2 == 0:
            print("Error! Division by zero is not allowed.")
            return
        result = num1 / num2

    print("Result:", result)


def km_to_miles():
    print("\n--- Kilometer to Miles Converter ---")
    km = get_number("Enter distance in kilometers: ")

    if km < 0:
        print("Distance cannot be negative.")
        return

    miles = km * 0.621371
    print("Distance in miles:", round(miles, 2))


def celsius_to_fahrenheit():
    print("\n--- Celsius to Fahrenheit Converter ---")
    celsius = get_number("Enter temperature in Celsius: ")

    fahrenheit = (celsius * 9 / 5) + 32
    print("Temperature in Fahrenheit:", round(fahrenheit, 2))


def currency_converter():
    print("\n--- Currency Converter ---")
    amount = get_number("Enter amount in INR: ")

    if amount < 0:
        print("Amount cannot be negative.")
        return

    rate = get_number("Enter current INR value of 1 USD: ")

    while rate <= 0:
        print("Exchange rate must be greater than zero.")
        rate = get_number("Enter a valid exchange rate: ")

    usd = amount / rate
    print("Amount in USD: $", round(usd, 2))


def main():
    while True:
        print("\n========== INTERACTIVE CALCULATOR ==========")
        print("1. Basic Calculator")
        print("2. Kilometer to Miles")
        print("3. Celsius to Fahrenheit")
        print("4. Currency Converter (INR to USD)")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            calculator()
        elif choice == "2":
            km_to_miles()
        elif choice == "3":
            celsius_to_fahrenheit()
        elif choice == "4":
            currency_converter()
        elif choice == "5":
            print("Thank you for using the calculator!")
            break
        else:
            print("Invalid choice! Please select between 1 and 5.")


main()
