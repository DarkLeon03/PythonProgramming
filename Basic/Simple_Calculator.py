#Ask the user to enter two numbers.
#Ask which operation they want (+, -, *, /).
#Perform that operation.
#Print the result.

while True:
    # Ask the user to enter two numbers
    number1 = float(input("Enter first number: "))
    number2 = float(input("Enter second number: "))

    # Show operation choices
    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")

    # Get user choice
    choice = input("Enter your choice (1/2/3/4/5): ")

    if choice == "1":
        print(f"Addition is: {number1 + number2}")
    elif choice == "2":
        print(f"Subtraction is: {number1 - number2}")
    elif choice == "3":
        print(f"Multiplication is: {number1 * number2}")
    elif choice == "4":
        if number2 != 0:
            print(f"Division is: {number1 / number2}")
        else:
            print("Error: Cannot divide by zero.")
    elif choice == "5":
        print("Exiting the calculator. Goodbye!")
        break
    else:
        print("Invalid choice. Please select from 1 to 5.")

    print("\n-----------------------\n")  # For better readability between rounds

