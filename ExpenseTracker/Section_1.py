import json
import os
from datetime import datetime

filename = "expenses.json"

if not os.path.exists(filename):
    with open(filename, "w") as f:
        json.dump([], f)

def add_expense():
    while True:
        print("Enter your expense:")

        price_input = input("Price? £__.__\n")
        try:
            amount = float(price_input)
            if amount <= 0:
                print("Amount must be greater than zero. Try again")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a number")
    print(f"You entered: £{round(amount, 2)}")

    while True:
        date_input = input("Date? 202X-XX-XX\n")
        try:
            datetime.strptime(date_input, "%Y-%m-%d")
            print("Valid date")
            break
        except ValueError:
            print("Invalid date format.")
            continue

    print(f"You entered {date_input}")

    while True:
        item_input = input("Category? Travel, Business, Leisure, Food, Housing, Other\n")
        if item_input.lower() in ["business", "leisure", "food", "housing", "other", "travel"]:
            print("Valid category")
            break
        else:
            print("Invalid Category")
            continue

    print(f"You entered {item_input}")
    
    new_expense = {
        "amount": round(amount, 2),
        "date": date_input,
        "category": item_input.capitalize()
    }

    with open(filename, "r") as f:
        expenses = json.load(f)

    expenses.append(new_expense)

    with open(filename, "w") as f:
        json.dump(expenses, f, indent=4)
    print("Expense saved!")



def view_expenses():
    with open(filename, "r") as f:
        expenses = json.load(f)
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("\n======= All Expenses =======")
    for i, expense in enumerate(expenses, start = 1):
        print(f"{i}. £{expense['amount']:.2f} | {expense["date"]} | {expense["category"]}")
    print(f"-----------------------")
    total = sum(exp["amount"] for exp in expenses)
    print(f"Total: £{total:.2f}\n")

def remove_expense():
    print("Here are your current expenses:\n")
    with open(filename, "r") as f:
        expenses = json.load(f)
    view_expenses()
    total_entries = len(expenses)

    while True:
        remove_1 = input("Do you want to remove an Expense? Y/N\n")
        if remove_1.lower() == "y":
            break
        elif remove_1.lower() == "n":
            print("Okay")
            return
        else:
            print("Invalid input")

    while True:
        remove_decision = input(f"Which expense would you like to remove? Between 1 and {total_entries}:\n")
        try:
            choice = int(remove_decision)
            if 1 <= choice <= total_entries:
                selected_item = expenses[choice - 1]
                print(f"You selected: {selected_item}")
                expenses.pop(choice - 1)
                with open(filename, "w") as file:
                    json.dump(expenses, file, indent=4)
                print("It has been deleted")
                view_expenses()
                break
            else:
                print("Invalid Number!")
        except ValueError:
            print("Invalid Input")




def menu():
    while True:
        print("Add Expense (1)\nRemove Expense (2)\nView Expenses (3)\nShut Down (4)")
        menu_decision = input("What do you want to do?\n")
        if int(menu_decision) == 1:
            add_expense()
        elif int(menu_decision) == 2:
            remove_expense()
        elif int(menu_decision) == 3:
            view_expenses()
        elif int(menu_decision) == 4:
            break
        else:
            print("Invalid Input")

menu()
