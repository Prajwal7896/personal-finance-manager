# User Manual

Start the program with `python main.py`.

1. **Add New Expense:** Enter a positive amount, category, date (`YYYY-MM-DD`) and description.
2. **View All Expenses:** Lists saved records.
3. **Category-wise Summary:** Displays transaction count, total, average and category totals.
4. **Generate Monthly Report:** Enter a month such as `2026-01`; a CSV report is written to `reports/`.
5. **Search Expenses:** Searches category and description text.
6. **Backup Data:** Creates a timestamped copy under `backups/`.
7. **Restore Backup:** Enter the path to an existing backup CSV.
8. **Delete Expense:** Select a record by its displayed number.
9. **Exit:** Closes the program.

The first run creates `data/expenses.csv` automatically.
