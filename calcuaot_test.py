
def addition(num1, num2):
    result = num1 + num2
    return result

def subtraction(num1, num2):
    result = num1 - num2
    return result

def multiplication(num1, num2):
    result = num1 * num2
    return result


def division(num1, num2):
    if num2 == 0:
        return "Error! Cannot divide by zero."
    else:
        result = num1 / num2
        return result


def calculator():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print("\nWhat do you want to Apply Opration ?")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        answer = addition(num1, num2)
        print("\nResult:", answer)
    elif choice == "2":
        answer = subtraction(num1, num2)
        print("\nResult:", answer)
    elif choice == "3":
        answer = multiplication(num1, num2)
        print("\nResult:", answer)
    elif choice == "4":
        answer = division(num1, num2)
        print("\nResult:", answer)
    else:
        print("Invalid choice! Please select 1 to 4.")


calculator()
