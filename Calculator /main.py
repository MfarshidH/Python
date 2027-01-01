
# Calculator Program
# This program performs basic mathematical operations:
# Addition, subtraction, multiplication, and division.
# It allows users to repeatedly select an operation,
# enter two numbers, and view the calculated result.
# It also handles invalid inputs and prevents division by zero.

while True:

    # Display the calculator menu and get the user's choice.
    try:
        add = int(input(
            "Enter a number to choose an operation:\n"
            "1. Addition (+)\n"
            "2. Subtraction (-)\n"
            "3. Multiplication (*)\n"
            "4. Division (/)\n"
            "5. Exit\n"
        ))

    # Handle non-numeric menu inputs.
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        continue

    # Addition: Get two numbers and calculate their sum.
    if add == 1:
        try:
            one = float(input("Enter first number: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        try:
            two = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        result = one + two
        print("The result is:", result)

    # Subtraction: Get two numbers and calculate their difference.
    elif add == 2:
        try:
            one = float(input("Enter first number: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        try:
            two = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        result = one - two
        print("The result is:", result)

    # Multiplication: Get two numbers and calculate their product.
    elif add == 3:
        try:
            one = float(input("Enter first number: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        try:
            two = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        result = one * two
        print("The result is:", result)

    # Division: Get two numbers and calculate their quotient.
    # Check whether the second number is zero before dividing.
    elif add == 4:
        try:
            one = float(input("Enter first number: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        try:
            two = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        if two == 0:
            print("Error: Division by zero is not allowed.")
        else:
            result = one / two
            print("The result is:", result)

    # Exit: Stop the calculator program.
    elif add == 5:
        print("Exiting the program.")
        break

    # Handle menu choices outside the valid range.
    else:
        print("Invalid choice. Please select a valid option 1-5.")
