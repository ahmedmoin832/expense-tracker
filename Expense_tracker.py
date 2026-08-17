import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"


def initialize_storage():
   
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump([], f)
        print(f"Created new storage file: {DATA_FILE}")


def load_expenses():
    
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
    
        print("Warning: could not read existing data. Starting with an empty list.")
        return []


def save_expenses(expenses):
   
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)



def add_expense():
   
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number (e.g. 250.50).")
        return

    category = input("Enter category (e.g. Food, Transport): ").strip()
    description = input("Enter description: ").strip()

    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    new_expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "timestamp": timestamp,
    }

    expenses = load_expenses()
    expenses.append(new_expense)
    save_expenses(expenses)

    print("Expense added successfully!\n")



def view_expenses():
    
    expenses = load_expenses()

    if not expenses:
        print("No expenses recorded yet.\n")
        return

    print("\n--- Expense Report ---")
    total = 0.0

    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. [{expense['timestamp']}] "
              f"{expense['category']} - {expense['description']} "
              f"-> Rs {expense['amount']:.2f}")
        total += expense["amount"]

    print("-----------------------")
    print(f"Total spent: Rs {total:.2f}\n")



def delete_expense():

    expenses = load_expenses()

    if not expenses:
        print("No expenses to delete.\n")
        return

    view_expenses()

    try:
        choice = int(input("Enter the number of the expense to delete: "))
        if 1 <= choice <= len(expenses):
            removed = expenses.pop(choice - 1)
            save_expenses(expenses)
            print(f"Deleted: {removed['description']} (Rs {removed['amount']:.2f})\n")
        else:
            print("Invalid number. No expense deleted.\n")
    except ValueError:
        print("Please enter a valid number.\n")



def main():
    initialize_storage()

    while True:
        print("===== CLI Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            delete_expense()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, 3, or 4.\n")


if __name__ == "__main__":
    main()
