# Expense Tracker
A simple terminal program to record expenses and save them to a CSV file that opens in Excel or Google Sheets.
## How to run

A menu is shown:
1. Add expense
2. Show totals by category
3. Save to CSV
4. Save and quit
The data is saved in expenses.csv in the same folder.

## Example
=== Expense Tracker ===

1. Add expense
2. Show totals by category
3. Save to CSV
4. Save and quit
Choose 1-4: 1
Date (YYYY-MM-DD): 2026-03-24
Category (food, travel, etc.): food
Amount: 4500
Expense added.

1. Add expense
2. Show totals by category
3. Save to CSV
4. Save and quit
Choose 1-4: 2

----- Spending by category -----
food : 4500.0
--------------------------------
Total : 4500.0

1. Add expense
2. Show totals by category
3. Save to CSV
4. Save and quit
Choose 1-4: 1
Date (YYYY-MM-DD): 2026-08-9 
Category (food, travel, etc.): shopping
Amount: 6000
Expense added.

1. Add expense
2. Show totals by category
3. Save to CSV
4. Save and quit
Choose 1-4: 2

----- Spending by category -----
food : 4500.0
shopping : 6000.0
--------------------------------
Total : 10500.0

1. Add expense
2. Show totals by category
3. Save to CSV
4. Save and quit
Choose 1-4: 3
Saved 2 expense(s) to expenses.csv

1. Add expense
2. Show totals by category
3. Save to CSV
4. Save and quit
Choose 1-4: 4
Saved 2 expense(s) to expenses.csv
Bye!

## How it covers the brief

- **Rows stored as dictionaries:** each expense is a dictionary like {"date": "2026-12-05", "category": "food", "amount": 120.5}`, kept in a list.
- **Totals by category:** total_by_category() loops through the list and adds the amounts into a dictionary.
- **Checks before saving:** is_valid_date()` and `is_valid_amount() run before an expense is added. If something is wrong, the expense is not saved and an error message is shown.

## Decisions I made

- Dates must be in YYYY-MM-DD format, because it is clear and sorts correctly in a spreadsheet.
- The amount must be a number greater than 0.
- Category is converted to lowercase so "Food" and "food" are counted together.
- The CSV file is written fresh each time you save, using the expenses entered in that run. If you want to keep older data, rename the old file before running again.
