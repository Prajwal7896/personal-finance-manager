"""Expense model and validation helpers."""
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation

@dataclass
class Expense:
    amount: Decimal
    category: str
    date: str
    description: str

    def __post_init__(self):
        self.amount = validate_amount(self.amount)
        self.category = validate_category(self.category)
        self.date = validate_date(self.date)
        self.description = str(self.description).strip()
        if not self.description:
            raise ValueError("Description cannot be empty.")

    def __str__(self):
        return f"{self.date} | {self.category}: ₹{self.amount:.2f} - {self.description}"

    def to_dict(self):
        return {
            "amount": f"{self.amount:.2f}",
            "category": self.category,
            "date": self.date,
            "description": self.description,
        }

def validate_amount(value):
    try:
        amount = Decimal(str(value)).quantize(Decimal("0.01"))
    except (InvalidOperation, ValueError):
        raise ValueError("Amount must be a valid number.") from None
    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    return amount

def validate_category(value):
    category = str(value).strip().title()
    if not category:
        raise ValueError("Category cannot be empty.")
    return category

def validate_date(value):
    try:
        parsed = date.fromisoformat(str(value).strip())
    except ValueError:
        raise ValueError("Date must be valid and use YYYY-MM-DD.") from None
    return parsed.isoformat()
