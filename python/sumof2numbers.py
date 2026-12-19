def calculator():
    print("================================")
    print("       PYTHON CALCULATOR")
    print("================================")

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")

    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        result = num1 + num2
        print("Addition result:", result)

    elif choice == "2":
        result = num1 - num2
        print("Subtraction result:", result)

    elif choice == "3":
        result = num1 * num2
        print("Multiplication result:", result)

    elif choice == "4":
        if num2 != 0:
            result = num1 / num2
            print("Division result:", result)
        else:
            print("Error: Cannot divide by zero!")

    elif choice == "5":
        if num2 != 0:
            result = num1 % num2
            print("Modulus result:", result)
        else:
            print("Error: Cannot perform modulus by zero!")

    else:
        print("Invalid choice! Please select between 1 and 5.")


calculator()