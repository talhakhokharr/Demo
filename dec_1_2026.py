# Python Programming Tasks – For and While Loops

# 1. Print Numbers (1 to 10)

for i in range(1, 11):
    print(i)

print (" Next Topic")
#  enevn number 
for i in range(2, 51, 2):
    print(i)

# # 3. Multiplication Table

# num = int(input("Enter a number: "))
# for i in range(1, 11):
#     print(num, "x", i, "=", num * i)

# # 4. Sum of Numbers (1 to 100)


# total = 0
# for i in range(1, 101):
#     total = total + i
# print("Sum =", total)

# 5. Factorial of a Number

# num = int(input("Enter a number: "))
# fact = 1
# for i in range(1, num + 1):
#     fact = fact * i
# print("Factorial =", fact)

# 6. Print Numbers (10 to 1)

# i = 10
# while i >= 1:
#     print(i)
# i = i - 1

# 7. Odd Numbers (1 to 50)

# i = 1
# while i <= 50:
#     print(i)
# i = i + 2

# 8. Sum of Digits

# num = int(input("Enter a number: "))
# total = 0
# while num > 0:
#     digit = num % 10
# total = total + digit
# num = num // 10
# print("Sum of digits =", total)

# 9. Guess the Number

# secret = 7
# guess = int(input("Guess the secret number: "))
# while guess != secret:
#     print("Wrong guess! Try again.")
# guess = int(input("Guess the secret number: "))
# print("Congratulations! Correct number.")

# 10. Password Checker

# password = "12345"
# user_password = input("Enter password: ")
# while user_password != password:
#     print("Incorrect password! Try again.")
# user_password = input("Enter password: ")
# print("Correct password! Access granted.")