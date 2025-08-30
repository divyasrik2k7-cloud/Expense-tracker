
import csv
from datetime import datetime

FILE = "expense.csv"

# Ensure file has header
def init_file():
    try:
        with open(FILE, "x", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Amount", "Category", "Description"])
    except FileExistsError:
        pass

# Add an expense
def record_expense(amount, category, description=""):
    date = datetime.now().strftime("%Y-%m-%d")
    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, amount, category, description])
    print("Expense added successfully!")

# View all expenses
def display_expenses():
    try:
        with open(FILE, "r") as f:
            reader = csv.reader(f)
            rows = list(reader)
            if not rows:
                print("No expenses found.")
                return
            print("Date\t\tAmount\tCategory\tDescription")
            print("-" * 50)
            for row in rows[1:]:  # skip header
                print("\t".join(row))
    except FileNotFoundError:
        print("No expenses file found.")

# Show total expenses
def total_money_spent():
    total = 0
    try:
        with open(FILE, "r") as f:
            reader = csv.reader(f)
            rows = list(reader)[1:]  # skip header
            for row in rows:
                try:
                    total += float(row[1])
                except (ValueError, IndexError):
                    continue
        print(f"Total Expenses: {total}")
    except FileNotFoundError:
        print("No expenses file found.")

# Delete expense by line number
def delete_expenses_spent(line_no):
    try:
        with open(FILE, "r") as f:
            rows = list(csv.reader(f))
        if 1 < line_no <= len(rows) - 1:  # ignoring header
            removed = rows.pop(line_no)
            with open(FILE, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerows(rows)
            print(f"Deleted expense: {removed}")
        else:
            print("Invalid expense ID")
    except FileNotFoundError:
        print("No expenses file found.")

# Filter by category
def filter_expenses_by_category(category):
    try:
        with open(FILE, "r") as f:
            reader = csv.reader(f)
            rows = list(reader)[1:]
            found = [row for row in rows if row[2].lower() == category.lower()]
            if found:
                for row in found:
                    print("\t".join(row))
            else:
                print("No expenses found for this category.")
    except FileNotFoundError:
        print("No expenses file found.")

# Monthly summary
def monthly_expenses_summary():
    month = datetime.now().strftime("%Y-%m")
    total = 0
    try:
        with open(FILE, "r") as f:
            rows = list(csv.reader(f))[1:]
            for row in rows:
                if row[0].startswith(month):
                    total += float(row[1])
        print(f"Total spent this month ({month}): {total}")
    except FileNotFoundError:
        print("No expenses file found.")

# Top spending category
def top_expense_category():
    category_totals = {}
    try:
        with open(FILE, "r") as f:
            rows = list(csv.reader(f))[1:]
            for row in rows:
                category = row[2]
                amount = float(row[1])
                category_totals[category] = category_totals.get(category, 0) + amount
        if category_totals:
            top = max(category_totals, key=category_totals.get)
            print(f"Top spending category: {top} ({category_totals[top]})")
        else:
            print("No expenses recorded.")
    except FileNotFoundError:
        print("No expenses file found.")

# Menu
def menu():
    init_file()
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Record Expenses")
        print("2. Display Expenses")
        print("3. Delete Expenses spent")
        print("4. Filter expenses by Category")
        print("5. Monthly expenses Summary")
        print("6. Total Expenses spent")
        print("7. Top Spending Category")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            amount = float(input("Amount: "))
            category = input("Category: ")
            desc = input("Description: ")
            record_expense(amount, category, desc)
        elif choice == "2":
            display_expenses()
        elif choice == "3":
            line = int(input("Enter line number of expense to delete (starting from 2): "))
            delete_expenses_speny(line)
        elif choice == "4":
            cat = input("Enter category: ")
            filter_expenses_by_category(cat)
        elif choice == "5":
            monthly_expense_summary()
        elif choice == "6":
            total_money_spent()
        elif choice == "7":
            top_expense_category()
        elif choice == "0":
            break
        else:
            print("Invalid choice!")

# Run program
menu()
