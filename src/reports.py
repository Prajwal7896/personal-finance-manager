"""Expense summaries and report export."""
import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

def summarize(expenses):
    total = sum((e.amount for e in expenses), Decimal("0.00"))
    count = len(expenses)
    by_category = defaultdict(lambda: Decimal("0.00"))
    for expense in expenses:
        by_category[expense.category] += expense.amount
    return {
        "count": count,
        "total": total,
        "average": (total / count).quantize(Decimal("0.01")) if count else Decimal("0.00"),
        "by_category": dict(sorted(by_category.items())),
    }

def monthly_expenses(expenses, year_month):
    if len(year_month) != 7 or year_month[4] != "-":
        raise ValueError("Month must use YYYY-MM.")
    return [e for e in expenses if e.date.startswith(year_month)]

def export_report(expenses, filename):
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["date", "category", "amount", "description"])
        writer.writeheader()
        for e in expenses:
            writer.writerow({"date": e.date, "category": e.category,
                             "amount": f"{e.amount:.2f}", "description": e.description})
    return path
