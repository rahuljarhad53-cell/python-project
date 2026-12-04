# Personal Expense Tracker (Python)

A desktop application built with **Python, Tkinter and SQLite**. It lets a user add, view, search and delete personal expenses. The data is stored locally in `expenses.db`.

## Features
- Add expense title, amount, category, date and optional note
- View expenses in a table
- Search by title, category or note
- Delete a selected expense
- Automatically calculate total spending
- Save data in a local SQLite database

## Requirements
- Python 3.9 or newer
- Tkinter (included with most standard Python installations)
- SQLite (included with Python)

No third-party packages are required.

## Run in VS Code
1. Extract the ZIP file.
2. Open the `Python_Expense_Tracker` folder in VS Code.
3. Open the terminal: **Terminal → New Terminal**.
4. Run:

   ```bash
   python main.py
   ```

   On some Windows systems, use `py main.py`.

5. The application window will open. Add an expense to begin.

## Project files
- `main.py` — complete application source code
- `README.md` — project overview and run instructions
- `requirements.txt` — dependency note
- `sample_data.csv` — optional sample expense data (the app does not import it automatically)

## GitHub upload
1. Create a new repository on GitHub, for example `python-expense-tracker`.
2. Extract this ZIP file.
3. Upload the files inside the folder (not the ZIP itself) using **Add file → Upload files**, or use Git:

   ```bash
   git init
   git add .
   git commit -m "Add Python Expense Tracker project"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/python-expense-tracker.git
   git push -u origin main
   ```

Replace `YOUR-USERNAME` with your GitHub username.

## How it works
1. `create_table()` creates the SQLite table if it does not already exist.
2. `add_expense()` validates the input and inserts a record using a parameterized SQL query.
3. `load_expenses()` reads records, applies the search filter and calculates total spending.
4. `delete_expense()` removes the selected record after confirmation.
5. Tkinter creates the graphical user interface.

## Database
The program creates `expenses.db` automatically in the same folder when it is run. Keep this file if you want to retain your expense records. Do not upload personal financial records to a public GitHub repository.
