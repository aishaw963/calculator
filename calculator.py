while True:
    print("\n===== SIMPLE CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Exit Program
    if choice == "5":
        print("Calculator Closed.")
        break

    # Check Valid Choice
    if choice in ["1", "2", "3", "4"]:

        # Input Numbers
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        # Addition
        if choice == "1":
            result = num1 + num2
            print("Result =", result)

        # Subtraction
        elif choice == "2":
            result = num1 - num2
            print("Result =", result)

        # Multiplication
        elif choice == "3":
            result = num1 * num2
            print("Result =", result)

        # Division
        elif choice == "4":
            if num2 != 0:
                result = num1 / num2
                print("Result =", result)
            else:
                print("Cannot divide by zero!")

    else:
        print("Invalid choice! Please try again.")
