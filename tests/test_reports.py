import unittest
from decimal import Decimal
from src.expense import Expense
from src.reports import summarize, monthly_expenses

class ReportTests(unittest.TestCase):
    def setUp(self):
        self.items = [
            Expense("100", "Food", "2026-01-01", "Breakfast"),
            Expense("200", "Food", "2026-01-02", "Lunch"),
            Expense("50", "Travel", "2026-02-01", "Bus"),
        ]

    def test_summary(self):
        result = summarize(self.items)
        self.assertEqual(result["total"], Decimal("350.00"))
        self.assertEqual(result["average"], Decimal("116.67"))
        self.assertEqual(result["by_category"]["Food"], Decimal("300.00"))

    def test_month_filter(self):
        self.assertEqual(len(monthly_expenses(self.items, "2026-01")), 2)

if __name__ == "__main__":
    unittest.main()
