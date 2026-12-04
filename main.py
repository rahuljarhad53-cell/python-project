"""
Personal Expense Tracker
A beginner-friendly Python + Tkinter + SQLite project.
Run: python main.py
"""

import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

DB_NAME = "expenses.db"
CATEGORIES = ["Food", "Travel", "Shopping", "Education", "Bills", "Health", "Other"]


def connect_db():
    return sqlite3.connect(DB_NAME)


def create_table():
    with connect_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                expense_date TEXT NOT NULL,
                note TEXT
            )
        """)


class ExpenseTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Expense Tracker")
        self.root.geometry("900x620")
        self.root.minsize(760, 520)
        self.root.configure(bg="#f3f5f9")

        self.title_var = tk.StringVar()
        self.amount_var = tk.StringVar()
        self.category_var = tk.StringVar(value=CATEGORIES[0])
        self.date_var = tk.StringVar(value=date.today().isoformat())
        self.note_var = tk.StringVar()
        self.search_var = tk.StringVar()

        self.build_ui()
        self.load_expenses()

    def build_ui(self):
        header = tk.Frame(self.root, bg="#243b55", pady=16)
        header.pack(fill="x")
        tk.Label(header, text="PERSONAL EXPENSE TRACKER",
                 font=("Arial", 20, "bold"), fg="white",
                 bg="#243b55").pack()
        tk.Label(header, text="Record, manage and understand your daily spending",
                 font=("Arial", 10), fg="#dce6f2",
                 bg="#243b55").pack(pady=(4, 0))

        form = tk.LabelFrame(self.root, text="Add New Expense",
                             font=("Arial", 11, "bold"),
                             bg="white", padx=12, pady=10)
        form.pack(fill="x", padx=16, pady=12)

        fields = [
            ("Expense title", self.title_var),
            ("Amount (₹)", self.amount_var),
            ("Date (YYYY-MM-DD)", self.date_var),
            ("Note (optional)", self.note_var),
        ]
        for index, (label, variable) in enumerate(fields):
            row, col = divmod(index, 2)
            tk.Label(form, text=label, bg="white").grid(
                row=row * 2, column=col, sticky="w", padx=8, pady=(3, 1))
            tk.Entry(form, textvariable=variable, width=34).grid(
                row=row * 2 + 1, column=col, sticky="ew", padx=8, pady=(0, 6))

        tk.Label(form, text="Category", bg="white").grid(
            row=0, column=2, sticky="w", padx=8, pady=(3, 1))
        ttk.Combobox(form, textvariable=self.category_var,
                     values=CATEGORIES, state="readonly",
                     width=27).grid(row=1, column=2, sticky="ew", padx=8)
        tk.Button(form, text="Add Expense", command=self.add_expense,
                  bg="#2878d0", fg="white", relief="flat",
                  padx=18, pady=7).grid(row=3, column=2, padx=8, pady=8, sticky="ew")
        for col in range(3):
            form.columnconfigure(col, weight=1)

        toolbar = tk.Frame(self.root, bg="#f3f5f9")
        toolbar.pack(fill="x", padx=16, pady=(0, 8))
        tk.Label(toolbar, text="Search:", bg="#f3f5f9").pack(side="left")
        search = tk.Entry(toolbar, textvariable=self.search_var, width=28)
        search.pack(side="left", padx=6)
        search.bind("<KeyRelease>", lambda event: self.load_expenses())
        tk.Button(toolbar, text="Delete Selected", command=self.delete_expense,
                  bg="#c0392b", fg="white", relief="flat",
                  padx=10, pady=5).pack(side="right")
        tk.Button(toolbar, text="Clear Search", command=self.clear_search,
                  relief="flat", padx=10, pady=5).pack(side="right", padx=6)

        table_frame = tk.Frame(self.root, bg="white")
        table_frame.pack(fill="both", expand=True, padx=16, pady=(0, 10))
        columns = ("id", "title", "amount", "category", "date", "note")
        self.tree = ttk.Treeview(table_frame, columns=columns,
                                 show="headings", height=12)
        headings = {
            "id": "ID", "title": "Expense", "amount": "Amount (₹)",
            "category": "Category", "date": "Date", "note": "Note"
        }
        widths = {"id": 45, "title": 180, "amount": 105,
                  "category": 115, "date": 110, "note": 190}
        for col in columns:
            self.tree.heading(col, text=headings[col])
            self.tree.column(col, width=widths[col], anchor="center")
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical",
                                  command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        footer = tk.Frame(self.root, bg="#243b55", pady=12)
        footer.pack(fill="x", side="bottom")
        self.total_label = tk.Label(footer, text="Total expenses: ₹0.00",
                                   font=("Arial", 13, "bold"),
                                   fg="white", bg="#243b55")
        self.total_label.pack()

    def add_expense(self):
        title = self.title_var.get().strip()
        amount_text = self.amount_var.get().strip()
        expense_date = self.date_var.get().strip()
        note = self.note_var.get().strip()
        category = self.category_var.get()

        if not title or not amount_text or not expense_date:
            messagebox.showwarning("Missing information",
                                   "Please enter title, amount and date.")
            return
        try:
            amount = float(amount_text)
            if amount <= 0:
                raise ValueError
            date.fromisoformat(expense_date)
        except ValueError:
            messagebox.showerror("Invalid input",
                                 "Enter a positive amount and date as YYYY-MM-DD.")
            return

        with connect_db() as conn:
            conn.execute(
                """INSERT INTO expenses
                   (title, amount, category, expense_date, note)
                   VALUES (?, ?, ?, ?, ?)""",
                (title, amount, category, expense_date, note)
            )

        self.title_var.set("")
        self.amount_var.set("")
        self.note_var.set("")
        self.date_var.set(date.today().isoformat())
        self.load_expenses()
        messagebox.showinfo("Saved", "Expense added successfully.")

    def load_expenses(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        keyword = self.search_var.get().strip()
        with connect_db() as conn:
            rows = conn.execute(
                """SELECT id, title, amount, category, expense_date, note
                   FROM expenses
                   WHERE title LIKE ? OR category LIKE ? OR note LIKE ?
                   ORDER BY expense_date DESC, id DESC""",
                (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")
            ).fetchall()
            total = conn.execute(
                "SELECT COALESCE(SUM(amount), 0) FROM expenses"
            ).fetchone()[0]

        for row in rows:
            self.tree.insert("", "end", values=(
                row[0], row[1], f"{row[2]:.2f}", row[3], row[4], row[5] or ""
            ))
        self.total_label.config(text=f"Total expenses: ₹{total:.2f}")

    def delete_expense(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Select a row",
                                   "Please select an expense to delete.")
            return
        if not messagebox.askyesno("Confirm delete",
                                   "Delete the selected expense?"):
            return
        expense_id = self.tree.item(selected[0], "values")[0]
        with connect_db() as conn:
            conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        self.load_expenses()

    def clear_search(self):
        self.search_var.set("")
        self.load_expenses()


if __name__ == "__main__":
    create_table()
    window = tk.Tk()
    app = ExpenseTracker(window)
    window.mainloop()
