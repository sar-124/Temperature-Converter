def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9


def celsius_to_kelvin(c):
    return c + 273.15


def kelvin_to_celsius(k):
    return k - 273.15


def fahrenheit_to_kelvin(f):
    return (f - 32) * 5/9 + 273.15


def kelvin_to_fahrenheit(k):
    return (k - 273.15) * 9/5 + 32


while True:

    print("\n===== TEMPERATURE CONVERTER =====")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")
    print("5. Fahrenheit to Kelvin")
    print("6. Kelvin to Fahrenheit")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == '7':
        print("Thank you for using Temperature Converter!")
        break

    if choice not in ['1', '2', '3', '4', '5', '6']:
        print("Invalid choice! Please try again.")
        continue

    try:
        temperature = float(input("Enter temperature: "))

        if choice == '1':
            result = celsius_to_fahrenheit(temperature)

        elif choice == '2':
            result = fahrenheit_to_celsius(temperature)

        elif choice == '3':
            result = celsius_to_kelvin(temperature)

        elif choice == '4':
            result = kelvin_to_celsius(temperature)

        elif choice == '5':
            result = fahrenheit_to_kelvin(temperature)

        elif choice == '6':
            result = kelvin_to_fahrenheit(temperature)

        if choice in ['3', '5', '6'] and result < 0:
            print("Invalid temperature below absolute zero!")
        elif choice in ['4', '6'] and temperature < 0:
            print("Kelvin cannot be negative!")
        else:
            print("Converted Temperature:", round(result, 2))

    except ValueError:
        print("Please enter a valid number!")
