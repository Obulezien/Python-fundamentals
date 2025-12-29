# Simple Calculator
# Percentage operator has been added

num1 = int(input("Enter first number: "))

print("Choose operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Modulus")
print("6. Percentage")
print("7. To binary")

choice = input("Enter choice (1/2/3/4/5/6/7): ")

if choice == "1":
    num2 = int(input("Enter second number: "))
    print("Result:", num1 + num2)
elif choice == "2":
    num2 = int(input("Enter second number: "))
    print("Result:", num1 - num2)
elif choice == "3":
    num2 = int(input("Enter second number: "))
    print("Result:", num1 * num2)
elif choice == "4":
    num2 = int(input("Enter second number: "))
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Error: Division by zero")
elif choice == "5":
    num2 = int(input("Enter second number: "))
    if num2 != 0:
        print("Result:", num1 % num2)
    else:
        print("Error: Division by zero")
elif choice == "6":
    num2 = int(input("Enter second number: "))
    print("Result:", num1/100 * num2)
elif choice == "7":
    print("Result:", bin(num1)[2:])
else:
    print("Invalid choice. Try again!")

