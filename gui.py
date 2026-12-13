
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkcalendar import DateEntry
import csv

from transaction import Transaction
from expense_manager import ExpenseManager

from charts import (
    show_income_expense_chart,
    show_expenses_by_category_chart,
    show_income_by_category_chart
)

from budget import (
    set_budget,
    get_budget_status,
    load_budgets
)

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class ExpenseApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Personal Expense Manager")
        self.root.geometry("1100x850")
        self.root.minsize(950, 700)

        self.manager = ExpenseManager()

        self.create_main_layout()
        self.refresh_dashboard()
        self.refresh_transactions_table()
        self.refresh_filter_categories()

    # =========================
    # Main Layout
    # =========================

    def create_main_layout(self):

        dashboard_frame = ttk.LabelFrame(
            self.root,
            text="Financial Dashboard"
        )
        dashboard_frame.pack(fill="x", padx=10, pady=5)

        self.income_label = ttk.Label(
            dashboard_frame,
            text="Total Income: 0"
        )
        self.income_label.grid(row=0, column=0, padx=15, pady=10)

        self.expense_label = ttk.Label(
            dashboard_frame,
            text="Total Expenses: 0"
        )
        self.expense_label.grid(row=0, column=1, padx=15, pady=10)

        self.balance_label = ttk.Label(
            dashboard_frame,
            text="Balance: 0"
        )
        self.balance_label.grid(row=0, column=2, padx=15, pady=10)

        # Add Transaction

        add_frame = ttk.LabelFrame(
            self.root,
            text="Add New Transaction"
        )
        add_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(add_frame, text="Type:").grid(
            row=0, column=0, padx=5, pady=5
        )

        self.type_combo = ttk.Combobox(
            add_frame,
            values=["expense", "income"],
            state="readonly",
            width=18
        )
        self.type_combo.grid(row=0, column=1, padx=5, pady=5)
        self.type_combo.set("expense")

        ttk.Label(add_frame, text="Title:").grid(
            row=1, column=0, padx=5, pady=5
        )

        self.title_entry = ttk.Entry(add_frame, width=21)
        self.title_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(add_frame, text="Amount:").grid(
            row=2, column=0, padx=5, pady=5
        )

        self.amount_entry = ttk.Entry(add_frame, width=21)
        self.amount_entry.grid(row=2, column=1, padx=5, pady=5)

        ttk.Label(add_frame, text="Category:").grid(
            row=3, column=0, padx=5, pady=5
        )

        self.category_entry = ttk.Entry(add_frame, width=21)
        self.category_entry.grid(row=3, column=1, padx=5, pady=5)

        ttk.Label(add_frame, text="Date:").grid(
            row=4, column=0, padx=5, pady=5
        )

        self.date_entry = DateEntry(
            add_frame,
            date_pattern="yyyy-mm-dd",
            width=18
        )
        self.date_entry.grid(row=4, column=1, padx=5, pady=5)

        ttk.Button(
            add_frame,
            text="Add Transaction",
            command=self.add_transaction
        ).grid(row=5, column=1, padx=5, pady=10)

        # Search and Filter

        filter_frame = ttk.LabelFrame(
            self.root,
            text="Search and Filter"
        )
        filter_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(filter_frame, text="Search:").grid(
            row=0, column=0, padx=5, pady=5
        )

        self.search_entry = ttk.Entry(filter_frame, width=20)
        self.search_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(filter_frame, text="Type:").grid(
            row=0, column=2, padx=5, pady=5
        )

        self.filter_type_combo = ttk.Combobox(
            filter_frame,
            values=["All", "income", "expense"],
            state="readonly",
            width=12
        )
        self.filter_type_combo.grid(row=0, column=3, padx=5, pady=5)
        self.filter_type_combo.set("All")

        ttk.Label(filter_frame, text="Category:").grid(
            row=0, column=4, padx=5, pady=5
        )

        self.filter_category_combo = ttk.Combobox(
            filter_frame,
            values=["All"],
            state="readonly",
            width=15
        )
        self.filter_category_combo.grid(row=0, column=5, padx=5, pady=5)
        self.filter_category_combo.set("All")

        ttk.Button(
            filter_frame,
            text="Search",
            command=self.search_transactions
        ).grid(row=0, column=6, padx=5, pady=5)

        ttk.Button(
            filter_frame,
            text="Apply Filter",
            command=self.apply_filters
        ).grid(row=0, column=7, padx=5, pady=5)

        ttk.Button(
            filter_frame,
            text="Reset",
            command=self.reset_filters
        ).grid(row=0, column=8, padx=5, pady=5)

        # Sorting

        sort_frame = ttk.LabelFrame(
            self.root,
            text="Sort Transactions"
        )
        sort_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(sort_frame, text="Sort By:").grid(
            row=0, column=0, padx=5, pady=5
        )

        self.sort_combo = ttk.Combobox(
            sort_frame,
            values=["Amount", "Date", "Title", "Type"],
            state="readonly",
            width=15
        )
        self.sort_combo.grid(row=0, column=1, padx=5, pady=5)
        self.sort_combo.set("Amount")

        ttk.Label(sort_frame, text="Order:").grid(
            row=0, column=2, padx=5, pady=5
        )

        self.sort_order_combo = ttk.Combobox(
            sort_frame,
            values=["Ascending", "Descending"],
            state="readonly",
            width=15
        )
        self.sort_order_combo.grid(row=0, column=3, padx=5, pady=5)
        self.sort_order_combo.set("Ascending")

        ttk.Button(
            sort_frame,
            text="Sort",
            command=self.sort_transactions
        ).grid(row=0, column=4, padx=5, pady=5)

        # Transactions Table

        table_frame = ttk.LabelFrame(
            self.root,
            text="Transactions"
        )
        table_frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=5
        )

        columns = (
            "type",
            "title",
            "amount",
            "category",
            "date"
        )

        self.transactions_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        self.transactions_table.heading("type", text="Type")
        self.transactions_table.heading("title", text="Title")
        self.transactions_table.heading("amount", text="Amount")
        self.transactions_table.heading("category", text="Category")
        self.transactions_table.heading("date", text="Date")

        self.transactions_table.column("type", width=100)
        self.transactions_table.column("title", width=180)
        self.transactions_table.column("amount", width=130)
        self.transactions_table.column("category", width=150)
        self.transactions_table.column("date", width=120)

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.transactions_table.yview
        )

        self.transactions_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.transactions_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(side="right", fill="y")

        # Double-click to show transaction details

        self.transactions_table.bind(
            "<Double-1>",
            self.show_transaction_details
        )

        # Edit / Delete / Export Buttons

        button_frame = ttk.Frame(self.root)
        button_frame.pack(fill="x", padx=10, pady=5)

        ttk.Button(
            button_frame,
            text="Edit Transaction",
            command=self.edit_transaction
        ).pack(side="left", padx=5)

        ttk.Button(
            button_frame,
            text="Delete Transaction",
            command=self.delete_transaction
        ).pack(side="left", padx=5)

        ttk.Button(
            button_frame,
            text="Export Transactions",
            command=self.export_transactions
        ).pack(side="left", padx=5)

        # Financial Tools

        features_frame = ttk.LabelFrame(
            self.root,
            text="Financial Tools"
        )
        features_frame.pack(fill="x", padx=10, pady=5)

        ttk.Button(
            features_frame,
            text="Financial Reports",
            command=self.show_financial_reports
        ).pack(side="left", padx=5, pady=5)

        ttk.Button(
            features_frame,
            text="Budget Management",
            command=self.show_budget_management
        ).pack(side="left", padx=5, pady=5)

        ttk.Button(
            features_frame,
            text="Budget Overview",
            command=self.show_budgets
        ).pack(side="left", padx=5, pady=5)

        ttk.Button(
            features_frame,
            text="Income vs Expenses",
            command=self.show_income_expense_chart
        ).pack(side="left", padx=5, pady=5)

        ttk.Button(
            features_frame,
            text="Expenses by Category",
            command=self.show_expenses_by_category_chart
        ).pack(side="left", padx=5, pady=5)

        ttk.Button(
            features_frame,
            text="Income by Category",
            command=self.show_income_by_category_chart
        ).pack(side="left", padx=5, pady=5)

    # =========================
    # Dashboard
    # =========================

    def refresh_dashboard(self):

        income = self.manager.get_total_income()
        expenses = self.manager.get_total_expenses()
        balance = self.manager.get_balance()

        self.income_label.config(
            text=f"Total Income: {income:,}"
        )

        self.expense_label.config(
            text=f"Total Expenses: {expenses:,}"
        )

        self.balance_label.config(
            text=f"Balance: {balance:,}"
        )

    # =========================
    # Add Transaction
    # =========================

    def add_transaction(self):

        transaction_type = self.type_combo.get()
        title = self.title_entry.get().strip()
        amount = self.amount_entry.get().strip()
        category = self.category_entry.get().strip()
        date = self.date_entry.get()

        if not title or not amount or not category:
            messagebox.showwarning(
                "Warning",
                "Please fill in all fields."
            )
            return

        try:
            amount = int(amount)

            if amount <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Amount",
                "Amount must be a positive integer."
            )
            return

        transaction = Transaction(
            transaction_type,
            title,
            amount,
            category,
            date
        )

        self.manager.add_transaction(transaction)

        self.title_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)
        self.category_entry.delete(0, tk.END)

        self.refresh_dashboard()
        self.refresh_transactions_table()
        self.refresh_filter_categories()

        messagebox.showinfo(
            "Success",
            "Transaction added successfully!"
        )

    # =========================
    # Search and Filter
    # =========================

    def get_filtered_transactions(self):

        transactions = list(
            enumerate(self.manager.transactions)
        )

        keyword = self.search_entry.get().strip().lower()
        transaction_type = self.filter_type_combo.get()
        category = self.filter_category_combo.get()

        filtered = []

        for index, transaction in transactions:

            if keyword and keyword not in transaction.title.lower():
                continue

            if transaction_type != "All":
                if transaction.transaction_type != transaction_type:
                    continue

            if category != "All":
                if transaction.category.lower() != category.lower():
                    continue

            filtered.append((index, transaction))

        return filtered

    def search_transactions(self):

        self.refresh_transactions_table()

    def apply_filters(self):

        self.refresh_transactions_table()

    def reset_filters(self):

        self.search_entry.delete(0, tk.END)
        self.filter_type_combo.set("All")
        self.filter_category_combo.set("All")

        self.refresh_transactions_table()

    def refresh_filter_categories(self):

        categories = sorted(
            {
                transaction.category
                for transaction in self.manager.transactions
            },
            key=str.lower
        )

        values = ["All"] + categories

        self.filter_category_combo["values"] = values

        if self.filter_category_combo.get() not in values:
            self.filter_category_combo.set("All")

    # =========================
    # Refresh Table
    # =========================

    def refresh_transactions_table(self):

        for item in self.transactions_table.get_children():
            self.transactions_table.delete(item)

        transactions = self.get_filtered_transactions()

        for index, transaction in transactions:

            self.transactions_table.insert(
                "",
                tk.END,
                iid=str(index),
                values=(
                    transaction.transaction_type,
                    transaction.title,
                    f"{transaction.amount:,}",
                    transaction.category,
                    transaction.date
                )
            )

    # =========================
    # Sorting
    # =========================

    def sort_transactions(self):

        sort_by = self.sort_combo.get()
        reverse = self.sort_order_combo.get() == "Descending"

        transactions = self.get_filtered_transactions()

        if sort_by == "Amount":
            transactions.sort(
                key=lambda item: item[1].amount,
                reverse=reverse
            )

        elif sort_by == "Date":
            transactions.sort(
                key=lambda item: item[1].date,
                reverse=reverse
            )

        elif sort_by == "Title":
            transactions.sort(
                key=lambda item: item[1].title.lower(),
                reverse=reverse
            )

        elif sort_by == "Type":
            transactions.sort(
                key=lambda item: item[1].transaction_type.lower(),
                reverse=reverse
            )

        for item in self.transactions_table.get_children():
            self.transactions_table.delete(item)

        for index, transaction in transactions:

            self.transactions_table.insert(
                "",
                tk.END,
                iid=str(index),
                values=(
                    transaction.transaction_type,
                    transaction.title,
                    f"{transaction.amount:,}",
                    transaction.category,
                    transaction.date
                )
            )

    # =========================
    # Show Transaction Details
    # =========================

    def show_transaction_details(self, event):

        selected = self.transactions_table.selection()

        if not selected:
            return

        index = int(selected[0])
        transaction = self.manager.transactions[index]

        details_window = tk.Toplevel(self.root)
        details_window.title("Transaction Details")
        details_window.geometry("420x350")
        details_window.resizable(False, False)

        details_frame = ttk.LabelFrame(
            details_window,
            text="Transaction Information"
        )
        details_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        details = [
            ("Type:", transaction.transaction_type),
            ("Title:", transaction.title),
            ("Amount:", f"{transaction.amount:,}"),
            ("Category:", transaction.category),
            ("Date:", transaction.date)
        ]

        for row, (label, value) in enumerate(details):

            ttk.Label(
                details_frame,
                text=label,
                font=("Arial", 11, "bold")
            ).grid(
                row=row,
                column=0,
                sticky="w",
                padx=15,
                pady=12
            )

            ttk.Label(
                details_frame,
                text=value,
                font=("Arial", 11)
            ).grid(
                row=row,
                column=1,
                sticky="w",
                padx=15,
                pady=12
            )

        ttk.Button(
            details_window,
            text="Close",
            command=details_window.destroy
        ).pack(pady=10)

    # =========================
    # Edit Transaction
    # =========================

    def edit_transaction(self):

        selected = self.transactions_table.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Please select a transaction first."
            )
            return

        index = int(selected[0])
        transaction = self.manager.transactions[index]

        edit_window = tk.Toplevel(self.root)
        edit_window.title("Edit Transaction")
        edit_window.geometry("400x370")
        edit_window.resizable(False, False)

        ttk.Label(edit_window, text="Type:").pack(pady=5)

        type_combo = ttk.Combobox(
            edit_window,
            values=["expense", "income"],
            state="readonly"
        )
        type_combo.pack()
        type_combo.set(transaction.transaction_type)

        ttk.Label(edit_window, text="Title:").pack(pady=5)

        title_entry = ttk.Entry(edit_window, width=30)
        title_entry.pack()
        title_entry.insert(0, transaction.title)

        ttk.Label(edit_window, text="Amount:").pack(pady=5)

        amount_entry = ttk.Entry(edit_window, width=30)
        amount_entry.pack()
        amount_entry.insert(0, str(transaction.amount))

        ttk.Label(edit_window, text="Category:").pack(pady=5)

        category_entry = ttk.Entry(edit_window, width=30)
        category_entry.pack()
        category_entry.insert(0, transaction.category)

        ttk.Label(edit_window, text="Date:").pack(pady=5)

        date_entry = DateEntry(
            edit_window,
            date_pattern="yyyy-mm-dd",
            width=27
        )
        date_entry.pack()

        try:
            date_entry.set_date(transaction.date)
        except (ValueError, TypeError):
            pass

        def save_changes():

            new_type = type_combo.get()
            new_title = title_entry.get().strip()
            new_amount = amount_entry.get().strip()
            new_category = category_entry.get().strip()
            new_date = date_entry.get()

            if not new_title or not new_amount or not new_category:
                messagebox.showwarning(
                    "Warning",
                    "Please fill in all fields."
                )
                return

            try:
                new_amount = int(new_amount)

                if new_amount <= 0:
                    raise ValueError

            except ValueError:
                messagebox.showerror(
                    "Invalid Amount",
                    "Amount must be a positive integer."
                )
                return

            self.manager.edit_transaction(
                transaction,
                new_type,
                new_title,
                new_amount,
                new_category,
                new_date
            )

            self.refresh_dashboard()
            self.refresh_transactions_table()
            self.refresh_filter_categories()

            edit_window.destroy()

            messagebox.showinfo(
                "Success",
                "Transaction updated successfully!"
            )

        ttk.Button(
            edit_window,
            text="Save Changes",
            command=save_changes
        ).pack(pady=15)

    # =========================
    # Delete Transaction
    # =========================

    def delete_transaction(self):

        selected = self.transactions_table.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Please select a transaction first."
            )
            return

        index = int(selected[0])
        transaction = self.manager.transactions[index]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete '{transaction.title}'?"
        )

        if confirm:

            self.manager.remove_transaction(transaction)

            self.refresh_dashboard()
            self.refresh_transactions_table()
            self.refresh_filter_categories()

            messagebox.showinfo(
                "Success",
                "Transaction deleted successfully!"
            )

    # =========================
    # Export CSV
    # =========================

    def export_transactions(self):

        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")],
            title="Export Transactions"
        )

        if not file_path:
            return

        try:
            with open(
                file_path,
                "w",
                newline="",
                encoding="utf-8-sig"
            ) as file:

                writer = csv.writer(file)

                writer.writerow([
                    "Type",
                    "Title",
                    "Amount",
                    "Category",
                    "Date"
                ])

                for transaction in self.manager.transactions:

                    writer.writerow([
                        transaction.transaction_type,
                        transaction.title,
                        transaction.amount,
                        transaction.category,
                        transaction.date
                    ])

            messagebox.showinfo(
                "Success",
                "Transactions exported successfully!"
            )

        except Exception as error:

            messagebox.showerror(
                "Export Error",
                str(error)
            )

    # =========================
    # Financial Reports
    # =========================

    def show_financial_reports(self):

        report_window = tk.Toplevel(self.root)
        report_window.title("Financial Reports")
        report_window.geometry("650x600")

        text = tk.Text(
            report_window,
            wrap="word",
            font=("Arial", 11)
        )
        text.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        income = self.manager.get_total_income()
        expenses = self.manager.get_total_expenses()
        balance = self.manager.get_balance()

        text.insert(tk.END, "===== FINANCIAL REPORT =====\n\n")
        text.insert(tk.END, f"Total Income: {income:,}\n")
        text.insert(tk.END, f"Total Expenses: {expenses:,}\n")
        text.insert(tk.END, f"Balance: {balance:,}\n\n")

        text.insert(
            tk.END,
            f"Income Transactions: {self.manager.get_income_count()}\n"
        )
        text.insert(
            tk.END,
            f"Expense Transactions: {self.manager.get_expense_count()}\n\n"
        )

        for transaction_type, label in [
            ("income", "Largest Income"),
            ("expense", "Largest Expense")
        ]:

            matching = [
                transaction
                for transaction in self.manager.transactions
                if transaction.transaction_type == transaction_type
            ]

            text.insert(tk.END, f"===== {label} =====\n")

            if matching:

                largest = max(
                    matching,
                    key=lambda transaction: transaction.amount
                )

                text.insert(
                    tk.END,
                    f"Title: {largest.title}\n"
                    f"Amount: {largest.amount:,}\n"
                    f"Category: {largest.category}\n"
                    f"Date: {largest.date}\n\n"
                )

            else:
                text.insert(tk.END, "No transactions found.\n\n")

        for transaction_type, label in [
            ("income", "Income by Category"),
            ("expense", "Expenses by Category")
        ]:

            category_totals = {}

            for transaction in self.manager.transactions:

                if transaction.transaction_type == transaction_type:

                    category_totals[transaction.category] = (
                        category_totals.get(transaction.category, 0)
                        + transaction.amount
                    )

            text.insert(tk.END, f"===== {label} =====\n")

            if category_totals:

                for category, total in sorted(
                    category_totals.items(),
                    key=lambda item: item[1],
                    reverse=True
                ):

                    text.insert(
                        tk.END,
                        f"{category}: {total:,}\n"
                    )

            else:
                text.insert(tk.END, "No data available.\n")

            text.insert(tk.END, "\n")

        text.config(state="disabled")

    # =========================
    # Budget Management
    # =========================

    def show_budget_management(self):

        budget_window = tk.Toplevel(self.root)
        budget_window.title("Budget Management")
        budget_window.geometry("400x300")

        ttk.Label(
            budget_window,
            text="Category:"
        ).pack(pady=5)

        category_entry = ttk.Entry(budget_window, width=30)
        category_entry.pack()

        ttk.Label(
            budget_window,
            text="Budget Amount:"
        ).pack(pady=5)

        amount_entry = ttk.Entry(budget_window, width=30)
        amount_entry.pack()

        def save_budget():

            category = category_entry.get().strip()
            amount = amount_entry.get().strip()

            if not category or not amount:
                messagebox.showwarning(
                    "Warning",
                    "Please fill in all fields."
                )
                return

            try:
                amount = int(amount)

                if amount <= 0:
                    raise ValueError

            except ValueError:
                messagebox.showerror(
                    "Invalid Amount",
                    "Budget must be a positive integer."
                )
                return

            set_budget(category, amount)

            category_entry.delete(0, tk.END)
            amount_entry.delete(0, tk.END)

            self.refresh_filter_categories()

            messagebox.showinfo(
                "Success",
                "Budget saved successfully!"
            )

        ttk.Button(
            budget_window,
            text="Save Budget",
            command=save_budget
        ).pack(pady=20)

    # =========================
    # Budget Overview
    # =========================

    def show_budgets(self):

        budgets = load_budgets()

        if not budgets:
            messagebox.showinfo(
                "Budget Overview",
                "No budgets have been set yet."
            )
            return

        budget_window = tk.Toplevel(self.root)
        budget_window.title("Budget Overview")
        budget_window.geometry("750x450")

        columns = (
            "category",
            "budget",
            "spent",
            "remaining",
            "status"
        )

        table = ttk.Treeview(
            budget_window,
            columns=columns,
            show="headings"
        )

        table.heading("category", text="Category")
        table.heading("budget", text="Budget")
        table.heading("spent", text="Spent")
        table.heading("remaining", text="Remaining")
        table.heading("status", text="Status")

        table.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        table.tag_configure("exceeded", background="#ffcccc")
        table.tag_configure("within", background="#ccffcc")
        table.tag_configure("used", background="#ffe6b3")

        exceeded_count = 0

        for category in budgets:

            status = get_budget_status(
                self.manager.transactions,
                category
            )

            if status is None:
                continue

            budget = status["budget"]
            spent = status["spent"]
            remaining = status["remaining"]

            if remaining < 0:
                status_text = "Exceeded"
                tag = "exceeded"
                exceeded_count += 1

            elif remaining == 0:
                status_text = "Fully Used"
                tag = "used"

            else:
                status_text = "Within Budget"
                tag = "within"

            table.insert(
                "",
                tk.END,
                values=(
                    category,
                    f"{budget:,}",
                    f"{spent:,}",
                    f"{remaining:,}",
                    status_text
                ),
                tags=(tag,)
            )

        warning_label = ttk.Label(
            budget_window,
            text="",
            font=("Arial", 11, "bold")
        )
        warning_label.pack(pady=10)

        if exceeded_count:
            warning_label.config(
                text=f"Warning: {exceeded_count} budget(s) exceeded!"
            )
        else:
            warning_label.config(
                text="All budgets are within their limits."
            )

    # =========================
    # Charts
    # =========================

    def show_income_expense_chart(self):

        show_income_expense_chart(
            self.manager.transactions
        )

    def show_expenses_by_category_chart(self):

        show_expenses_by_category_chart(
            self.manager.transactions
        )

    def show_income_by_category_chart(self):

        show_income_by_category_chart(
            self.manager.transactions
        )


# =========================
# Run Application
# =========================

if __name__ == "__main__":

    root = tk.Tk()

    app = ExpenseApp(root)

    root.mainloop()
