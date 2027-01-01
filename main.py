from datetime_operations import *
from math_operations import *
from random_operations import *
from unique_identifier import *
from file_manager import *
from module_checke import * 




def datetime_menu():
    print("\nDatetime and Time Operations:")
    print("1. Display current date and time")
    print("2. Calculate difference between two dates/times")
    print("3. Format date into custom format")
    print("4. Stopwatch")
    print("5. Countdown Timer")
    print("6. Back to Main Menu")

    while True:
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nCurrent Date and Time:", show_datetime())

        elif choice == "2":
            first = input("Enter the first date (YYYY-MM-DD): ")
            second = input("Enter the second date (YYYY-MM-DD): ")
            print("Difference:", find_difference(first, second))

        elif choice == "3":
            date = input("Enter date (YYYY-MM-DD): ")
            print("Formatted Date:", change_date_format(date))

        elif choice == "4":
            start_stopwatch()

        elif choice == "5":
            seconds = int(input("Enter countdown seconds: "))
            start_countdown(seconds)

        elif choice == "6":
            break

        else:
            print("Invalid choice!")

        print("==============================")


def math_menu():
    print("\nMathematical Operations:")
    print("1. Calculate Factorial")
    print("2. Solve Compound Interest")
    print("3. Trigonometric Calculations")
    print("4. Area of Geometric Shapes")
    print("5. Back to Main Menu")

    while True:
        choice = input("Enter your choice: ")

        if choice == "1":
            num = int(input("Enter a number: "))
            print("Factorial:", find_factorial(num))

        elif choice == "2":
            amount = float(input("Enter principal amount: "))
            rate = float(input("Enter rate of interest (in %): "))
            duration = float(input("Enter time (in years): "))
            interest = find_compound_interest(amount, rate, duration)
            print("Compound Interest:", amount + interest)

        elif choice == "3":
            degree = float(input("Enter angle in degrees: "))
            sin_value, cos_value, tan_value = calculate_trigonometry(degree)
            print("Sin:", sin_value)
            print("Cos:", cos_value)
            print("Tan:", tan_value)

        elif choice == "4":
            print("1. Circle")
            print("2. Rectangle")
            print("3. Triangle")

            shape = input("Choose shape: ")

            if shape == "1":
                radius = float(input("Enter radius: "))
                print("Area:", circle_area(radius))

            elif shape == "2":
                length = float(input("Enter length: "))
                breadth = float(input("Enter breadth: "))
                print("Area:", rectangle_area(length, breadth))

            elif shape == "3":
                base = float(input("Enter base: "))
                height = float(input("Enter height: "))
                print("Area:", triangle_area(base, height))

        elif choice == "5":
            break

        else:
            print("Invalid choice!")

        print("==============================")


def random_menu():
    print("\nRandom Data Generation:")
    print("1. Generate Random Number")
    print("2. Generate Random List")
    print("3. Create Random Password")
    print("4. Generate Random OTP")
    print("5. Back to Main Menu")

    while True:
        choice = input("Enter your choice: ")

        if choice == "1":
            print("Generated Random Number:", generate_number(1, 100))

        elif choice == "2":
            total = int(input("Enter list size: "))
            print("Generated List:", generate_list(total, 1, 100))

        elif choice == "3":
            size = int(input("Enter password length: "))
            print("Generated Password:", generate_password(size))

        elif choice == "4":
            print("Generated OTP:", generate_otp())

        elif choice == "5":
            break

        else:
            print("Invalid choice!")

        print("==============================")


def file_menu():
    print("\nFile Operations (Custom Module):")
    print("1. Create a new file")
    print("2. Write to a file")
    print("3. Read from a file")
    print("4. Append to a file")
    print("5. Back to Main Menu")

    while True:
        choice = input("Enter your choice: ")

        if choice == "1":
            filename = input("Enter file name: ")
            print(make_file(filename))

        elif choice == "2":
            filename = input("Enter file name: ")
            data = input("Enter data to write: ")
            print(save_file(filename, data))

        elif choice == "3":
            filename = input("Enter file name: ")
            print("File Content:")
            print(get_file(filename))

        elif choice == "4":
            filename = input("Enter file name: ")
            data = input("Enter data to append: ")
            print(add_file(filename, data))

        elif choice == "5":
            break

        else:
            print("Invalid choice!")

        print("==============================")


def main():
    while True:
        print("\n==============================")
        print("Welcome to Multi-Utility Toolkit")
        print("==============================")
        print("Choose an option:")
        print("1. Datetime and Time Operations")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. Generate Unique Identifiers (UUID)")
        print("5. File Operations (Custom Module)")
        print("6. Explore Module Attributes (dir())")
        print("7. Exit")
        print("==============================")

        choice = input("Enter your choice: ")

        if choice == "1":
            datetime_menu()

        elif choice == "2":
            math_menu()

        elif choice == "3":
            random_menu()

        elif choice == "4":
            print("\nGenerate Unique Identifiers:")
            print("Generated UUID:", generate_uuid())

        elif choice == "5":
            file_menu()

        elif choice == "6":
            print("\nExplore Module Attributes:")
            name = input("Enter module name to explore: ")
            result = check_module(name)

            if result is None:
                print("Module not found!")
            else:
                print("Available Attributes in", name, "module:")
                print(result)

        elif choice == "7":
            print("\nThank you for using the Multi-Utility Toolkit!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
