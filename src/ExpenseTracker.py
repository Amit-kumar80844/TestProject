import csv
import os
from datetime import datetime
from collections import defaultdict

DATA_FILE = "expenses.csv"


class Expense:
    def __init__(self, date, category, amount, description):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.description = description

    def to_list(self):
        return [self.date, self.category, str(self.amount), self.description]


class ExpenseTracker:
    def __init__(self, filename):
        self.filename = filename
        self.expenses = []
        self.load_data()

    def load_data(self):
        if not os.path.exists(self.filename):
            return
        with open(self.filename, "r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) == 4:
                    self.expenses.append(Expense(*row))

    def save_expense(self, expense):
        with open(self.filename, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(expense.to_list())

    def add_expense(self, category, amount, description):
        date = datetime.now().strftime("%Y-%m-%d")
        expense = Expense(date, category, amount, description)
        self.expenses.append(expense)
        self.save_expense(expense)

    def list_expenses(self):
        if not self.expenses:
            print("No expenses recorded.")
            return

        print("\nDate        Category       Amount     Description")
        print("-" * 55)
        for e in self.expenses:
            print(f"{e.date:12}{e.category:14}{e.amount:10.2f}   {e.description}")

    def monthly_summary(self, year, month):
        total = 0
        category_totals = defaultdict(float)

        for e in self.expenses:
            d = datetime.strptime(e.date, "%Y-%m-%d")
            if d.year == year and d.month == month:
                total += e.amount
                category_totals[e.category] += e.amount

        print(f"\nSummary for {year}-{month:02d}")
        print("-" * 35)
        for cat, amt in category_totals.items():
            print(f"{cat:15} : {amt:8.2f}")
        print("-" * 35)
        print(f"Total Spent     : {total:8.2f}")

    def category_report(self, category):
        total = 0
        print(f"\nExpenses in category: {category}")
        print("-" * 45)
        for e in self.expenses:
            if e.category.lower() == category.lower():
                print(f"{e.date:12}{e.amount:10.2f}   {e.description}")
                total += e.amount
        print("-" * 45)
        print(f"Total: {total:.2f}")


def show_menu():
    print("\n==== Personal Expense Tracker ====")
    print("1. Add expense")
    print("2. List all expenses")
    print("3. Monthly summary")
    print("4. Category report")
    print("5. Exit")


def main():
    tracker = ExpenseTracker(DATA_FILE)

    while True:
        show_menu()
        choice = input("Enter choice: ").strip()

        if choice == "1":
            category = input("Category: ")
            amount = float(input("Amount: "))
            description = input("Description: ")
            tracker.add_expense(category, amount, description)
            print("Expense added successfully.")

        elif choice == "2":
            tracker.list_expenses()

        elif choice == "3":
            year = int(input("Year (YYYY): "))
            month = int(input("Month (1-12): "))
            tracker.monthly_summary(year, month)

        elif choice == "4":
            category = input("Category name: ")
            tracker.category_report(category)

        elif choice == "5":
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
