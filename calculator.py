# Simple Calculator
# Percentage operator has been added
def main():
    run()

def run():
     while True:
        print("Choose operation (or 'q' to quit):")        
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Modulus")
        print("6. Percentage")
        print("7. To binary")
        print("8. Average")
                
        choice = input("Enter choice (1/2/3/4/5/6/7/8): ")

        if choice == "1":
            print("***Addition***")
            num1 = int(input("Enter first number: "))
            num2 = int(input("Enter second number: "))
            print(f"{num1} + {num2}:", num1 + num2)        
        elif choice == "2":
            print("***Subtraction***")
            num1 = int(input("Enter first number: "))
            num2 = int(input("Enter second number: "))
            print(f"{num1} - {num2}:", num1 - num2)
        elif choice == "3":
            print("***Multiplication***")
            num1 = int(input("Enter first number: "))
            num2 = int(input("Enter second number: "))
            print(f"{num1} * {num2}:", num1 * num2)
        elif choice == "4":
            print("***Division***")
            num1 = int(input("Enter first number: "))
            num2 = int(input("Enter second number: "))
            if num2 != 0:
                print(f"{num1} / {num2}:", num1 / num2)
            else:
                print("Error: Division by zero")
        elif choice == "5":
            print("***Modulus***")
            num1 = int(input("Enter first number: "))
            num2 = int(input("Enter second number: "))
            if num2 != 0:
                print(f"{num1} % {num2}:", num1 % num2)
            else:
                print("Error: Division by zero")
        elif choice == "6":
            print("***Percentage***")
            num1 = int(input("Enter first number: "))
            num2 = int(input("Enter second number: "))
            print(f"{num1}/100 * {num2}:", num1/100 * num2)
        elif choice == "7":
            print("***Binary conversion***")
            num = int(input("Enter number: "))
            print(f"{num} to binary:", bin(num)[2:])
        elif choice == "8":
            cal_average()
        elif choice == "q":            
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again!")

def enter_scores():
        inputs = input("Enter comma-separated scores: ")
        try:
            arr = [int(n) for n in inputs.replace(" ",",").split(",")]
            return arr
        except ValueError:
            print("Invalid number detected!")  
            return []      

def cal_average():
    scores = enter_scores()
    print("Scores: ",scores)
    print("Average score: ",sum(scores)/len(scores),"\n\n")
    run()



if __name__ == "__main__":
    main()