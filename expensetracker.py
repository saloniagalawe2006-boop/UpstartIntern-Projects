import csv
from datetime import datetime

FILE_NAME = "expenses.csv"
expenses = []


def is_valid_date(date_text):
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def is_valid_amount(amount_text):
    try:
        amount = float(amount_text)
    except ValueError:
        return False
    return amount > 0


def add_expense():
    date = input("Date (YYYY-MM-DD): ").strip()
    if not is_valid_date(date):
        print("Invalid date. Use the format YYYY-MM-DD. Expense not saved.")
        return

    category = input("Category (food, travel, etc.): ").strip().lower()
    if category == "":
        print("Category cannot be empty. Expense not saved.")
        return

    amount = input("Amount: ").strip()
    if not is_valid_amount(amount):
        print("Invalid amount. It must be a number greater than 0. Expense not saved.")
        return

    expense = {
        "date": date,
        "category": category,
        "amount": round(float(amount), 2),
    }
    expenses.append(expense)
    print("Expense added.")


def total_by_category():
    totals = {}
    for expense in expenses:
        category = expense["category"]
        if category in totals:
            totals[category] += expense["amount"]
        else:
            totals[category] = expense["amount"]
    return totals


def show_totals():
    if len(expenses) == 0:
        print("No expenses yet.")
        return

    totals = total_by_category()
    print()
    print("----- Spending by category -----")
    grand_total = 0
    for category in totals:
        print(category + " : " + str(round(totals[category], 2)))
        grand_total += totals[category]
    print("--------------------------------")
    print("Total : " + str(round(grand_total, 2)))


def save_to_csv():
    if len(expenses) == 0:
        print("Nothing to save.")
        return

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "category", "amount"])
        writer.writeheader()
        writer.writerows(expenses)
    print("Saved " + str(len(expenses)) + " expense(s) to " + FILE_NAME)


def main():
    print("=== Expense Tracker ===")
    while True:
        print()
        print("1. Add expense")
        print("2. Show totals by category")
        print("3. Save to CSV")
        print("4. Save and quit")
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_totals()
        elif choice == "3":
            save_to_csv()
        elif choice == "4":
            save_to_csv()
            print("Bye!")
            break
        else:
            print("Please enter 1, 2, 3 or 4.")


main()