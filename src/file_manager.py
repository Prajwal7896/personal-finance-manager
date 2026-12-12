"""CSV persistence for expenses."""
import csv
from pathlib import Path
from src.expense import Expense

FIELDNAMES = ["amount", "category", "date", "description"]

class FileManager:
    def __init__(self, filename="data/expenses.csv"):
        self.path = Path(filename)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.save([])

    def load(self):
        expenses = []
        if not self.path.exists():
            return expenses
        with self.path.open("r", newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            for line_number, row in enumerate(reader, start=2):
                try:
                    expenses.append(Expense(
                        amount=row["amount"],
                        category=row["category"],
                        date=row["date"],
                        description=row["description"],
                    ))
                except (ValueError, KeyError, TypeError) as exc:
                    raise ValueError(f"Invalid expense data at CSV line {line_number}: {exc}") from exc
        return expenses

    def save(self, expenses):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(item.to_dict() for item in expenses)

    def add(self, expense):
        expenses = self.load()
        expenses.append(expense)
        self.save(expenses)
        return expense
