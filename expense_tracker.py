def show_menu():
    print("\n ===personal Expense Tracker=== ")
    print("Expense Tracker Menu:")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total & Category Breakdown")
    print("4. Delete Expense")
    print("5. Exit")


def add_expense(expenses, categories):
    description = input("Enter the description of the expense:")

    while description == " ":
        print("Description cannot be empty.")
        description = input("Enter the description of the expense: ")

    amount = float(input("Enter amount (₹): "))
    while amount <= 0:
        print("Amount must be greater than zero.")
        amount = float(input("Enter amount (₹): "))

    print("Select a category:")
    for catagory in catagories:
        print(" ", catagory)

    catagory = input("Enter catagories: ")
    while catagory not in catagories:
        print("Invalid category. Please select from the available categories.")
        catagory = input("Enter category: ")

    expense = [description, amount, catagory]
    expenses = expenses + [expense]
    print("Expenses added successfully!")
    return expenses


def view_expanses(expenses):
    if len(expenses) == 0:
        print("no expenses to display.")
    else:
        print("\nExpanses:")
        for i in range(len(expenses)):
            print(f"{i+1}. Description: {expenses[i][0]}, Amount: ₹{expenses[i][1]}, Category: {expenses[i][2]}")


def view_total_and_breakdown(expenses, catagories):
    
    
    if len(expenses) == 0:
        print("No expenses to show breakdown.")
    else:
        total = 0
        for i in range(len(expenses)):
            total = total + expenses[i][1]

        print(f"\nTotal Expenses: ₹{total}")
        print("Category Breakdown:")
        for catagory in catagories:
            cat_total = 0
            for i in range(len(expenses)):
                if expenses[i][2] == catagory:
                    cat_total = cat_total + expenses[i][1]
            print(f"  {catagory}: ₹{cat_total}")


def delete_expense(expenses):
    if len(expenses) == 0:
        print("No expenses to delete.")
        return expenses


expenses = []
catagories = ["Food", "Transportation", "Entertainment", "Utilities", "Others"]


while True:
    show_menu()
    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        expenses = add_expense(expenses, catagories)
    elif choice == "2":
        view_expanses(expenses)
    elif choice == "3":
        view_total_and_breakdown(expenses, catagories)
    elif choice == "4":
        expenses = delete_expense(expenses)
    elif choice == "5":
        print("Exiting Expense Tracker. Byebye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 5.")