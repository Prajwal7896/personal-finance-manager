"""Interactive command-line menu."""
from pathlib import Path
from src.expense import Expense
from src.file_manager import FileManager
from src.reports import summarize, monthly_expenses, export_report
from src.backup import create_backup, restore_backup
from src.utils import CATEGORIES, prompt_non_empty, prompt_date

def _show_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return
    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. {expense}")

def _show_summary(expenses):
    result = summarize(expenses)
    print(f"Transactions: {result['count']}")
    print(f"Total: ₹{result['total']:.2f}")
    print(f"Average: ₹{result['average']:.2f}")
    print("Category-wise totals:")
    if not result["by_category"]:
        print("  No data")
    for category, amount in result["by_category"].items():
        print(f"  {category}: ₹{amount:.2f}")

def run_app():
    manager = FileManager()
    while True:
        print("\n" + "=" * 42)
        print("       PERSONAL FINANCE MANAGER")
        print("=" * 42)
        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. Category-wise Summary")
        print("4. Generate Monthly Report")
        print("5. Search Expenses")
        print("6. Backup Data")
        print("7. Restore Backup")
        print("8. Delete Expense")
        print("9. Exit")
        choice = input("Enter your choice (1-9): ").strip()

        try:
            expenses = manager.load()
            if choice == "1":
                amount = prompt_non_empty("Amount (₹): ")
                print("Categories:", ", ".join(CATEGORIES))
                category = prompt_non_empty("Category: ")
                expense_date = prompt_date()
                description = prompt_non_empty("Description: ")
                manager.add(Expense(amount, category, expense_date, description))
                print("Expense added successfully!")
            elif choice == "2":
                _show_expenses(expenses)
            elif choice == "3":
                _show_summary(expenses)
            elif choice == "4":
                month = prompt_non_empty("Month (YYYY-MM): ")
                selected = monthly_expenses(expenses, month)
                _show_summary(selected)
                output = export_report(selected, f"reports/report_{month}.csv")
                print(f"Report exported to {output}")
            elif choice == "5":
                term = prompt_non_empty("Search description or category: ").casefold()
                matches = [e for e in expenses if term in e.description.casefold()
                           or term in e.category.casefold()]
                _show_expenses(matches)
            elif choice == "6":
                print(f"Backup created: {create_backup(manager.path)}")
            elif choice == "7":
                backup = prompt_non_empty("Backup file path: ")
                restore_backup(backup, manager.path)
                print("Backup restored successfully.")
            elif choice == "8":
                _show_expenses(expenses)
                if expenses:
                    raw = prompt_non_empty("Enter expense number to delete: ")
                    index = int(raw) - 1
                    if index < 0 or index >= len(expenses):
                        raise ValueError("Expense number is out of range.")
                    removed = expenses.pop(index)
                    manager.save(expenses)
                    print(f"Deleted: {removed}")
            elif choice == "9":
                print("Thank you for using Personal Finance Manager!")
                break
            else:
                print("Please choose a number from 1 to 9.")
        except (ValueError, OSError) as exc:
            print(f"Error: {exc}")
        input("\nPress Enter to continue...")
