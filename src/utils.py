"""Small input helpers used by the command-line interface."""
from datetime import date

CATEGORIES = ["Food", "Transport", "Entertainment", "Shopping", "Bills",
              "Health", "Education", "Other"]

def prompt_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Please enter a value.")

def prompt_date(prompt="Date (YYYY-MM-DD, blank for today): "):
    value = input(prompt).strip()
    return value or date.today().isoformat()
