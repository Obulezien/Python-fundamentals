# Expense Tracker
# Part of AI Mastery Journey

FILENAME = "expenses_db.txt"

def add_expense():
    amount = input("Enter expense amount: ")
    category = input("Enter expense category: ")
    description = input("Enter description: ")

    with open(FILENAME, "a") as file:
        file.write(f"{amount},{category},{description}\n")

    print("Expense added successfully.\n")

def view_expenses():
    print("\n--- All Expenses ---")
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                amount, category, description = line.strip().split(",")
                print(f"₦{amount} | {category} | {description}")
    except FileNotFoundError:
        print("No expenses found.\n")

def total_expenses():
    total = 0
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                amount = float(line.strip().split(",")[0])
                total += amount
        print(f"\nTotal Expenses: ₦{total}\n")
    except FileNotFoundError:
        print("No expenses found.\n")

def main():
    while True:
        print("Expense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.\n")

if __name__ == "__main__":
    main()
