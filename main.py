# # Varibale Declaration

# num1 = 10;
# num2= 20;



# add = num1 + num2;
# print(add);

# sub = num1 - num2;
# print(sub);

# mod = num1 / num2;
# print(mod);

# divd = num1 + num2;
# print(divd)

# Simple Beginner Level Calculator

# Addition Function
def addition(num1, num2):
    result = num1 + num2
    return result


# Subtraction Function
def subtraction(num1, num2):
    result = num1 - num2
    return result


# Multiplication Function
def multiplication(num1, num2):
    result = num1 * num2
    return result


# Division Function
def division(num1, num2):
    if num2 == 0:
        return "Error! Cannot divide by zero."
    else:
        result = num1 / num2
        return result


# Main Calculator Function
def calculator():

    while True:

        print("\n==========================")
        print("     SIMPLE CALCULATOR")
        print("==========================")

        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "5":
            print("Thank you for using calculator!")
            break

        elif choice == "1" or choice == "2" or choice == "3" or choice == "4":

            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == "1":
                answer = addition(num1, num2)

            elif choice == "2":
                answer = subtraction(num1, num2)

            elif choice == "3":
                answer = multiplication(num1, num2)

            elif choice == "4":
                answer = division(num1, num2)

            print("\nResult:", answer)

        else:
            print("Invalid choice! Please select 1 to 5.")


# Calling Main Function
calculator()
