#This is a management of money project
#This is first file that we use to make main menu

from transaction import Transaction
from expense_manager import ExpenseManager
#we add this code in section 10 after making the file named reports.py 
from reports import (
    get_transactions_by_category,
    get_largest_transaction,
    display_category_report,
    display_largest_transaction
)
#in section 11 after making the budget.py file we should add this code to use that file
from budget import set_budget, get_budget_status, display_budgets

#in section 12 after making the charts.py file to show the charts of our transaction we added this code to main.py
from charts import (
    show_income_expense_chart,
    show_expenses_by_category_chart,
    show_income_by_category_chart
)

manager = ExpenseManager()

#in section 6 and the section 6/3 we added this coded to our main.py file to show transactions
def display_transactions(transactions):

    if not transactions:
        print("No transactions found!")
        return

    for index, transaction in enumerate(transactions, start=1):
        print(f"\nTransaction #{index}")
        print(f"Type: {transaction.transaction_type}")
        print(f"Title: {transaction.title}")
        print(f"Amount: {transaction.amount}")
        print(f"Category: {transaction.category}")
        print(f"Date: {transaction.date}")
        print("-" * 30)

#we changed the file after making transaction.py and expense_manager.py
 
while True:
    print("\n===== Personal Expense Manager =====")
    print("1. Add Transaction")
    print("2. View Transactions")
    print("3. Financial Reports")
    print("4. Manage Budget")
    print("5. Exit")
    print("===================================")

    choice = input("Enter your choice: ")

    if choice == "1":

        transaction_type = input("Transaction type (income/expense): ").lower()

        while transaction_type not in ["income", "expense"]:
            print("Invalid transaction type!")
            transaction_type = input("Enter income or expense: ").lower()

        title = input("Title: ")

        while True:
            try:
                amount = int(input("Amount: "))

                if amount > 0:
                    break
                else:
                    print("Amount must be greater than zero!")

            except ValueError:
                print("Please enter a valid number! (NOT STR)")

        category = input("Category: ")
        date = input("Date (YYYY-MM-DD): ")

        transaction = Transaction(
            transaction_type,
            title,
            amount,
            category,
            date
        )

        manager.add_transaction(transaction)

        print("\nTransaction added successfully!")

#in section 6 and in section 6/4 we changed the menu of transactions
    elif choice == "2":

        while True:
            print("\n===== Transaction Management =====")
            print("1. View All Transactions")
            print("2. Search Transactions")
            print("3. Delete Transaction")
            print("4. Edit Transaction")
            print("5. Back to Main Menu")
            print("=================================")

            sub_choice = input("Enter your choice(1/5): ")

            if sub_choice == "1":
            #view all transactios
                transactions = manager.get_transactions()
                display_transactions(transactions)

            elif sub_choice == "2":
            #search transactions
                keyword = input("Enter title to search: ")
                results = manager.search_transactions(keyword)
                display_transactions(results)

            elif sub_choice == "3":
            #Delete transactions
                transactions = manager.get_transactions()
                display_transactions(transactions)

                if transactions:
                    try:
                        index = int(input("Enter transaction number to delete(the number should start from 1): "))

                        if 1 <= index <= len(transactions):
                            transaction = transactions[index - 1]
                            manager.remove_transaction(transaction)
                            print("Transaction deleted successfully!")

                        else:
                            print("Invalid transaction number!")

                    except ValueError:
                        print("Please enter a valid number!(the number should be between 1 and len(transactions) )")
#in section 7 after adding the edit function in expense_manager.py we add this code to can editting the our transactios 
            elif sub_choice == "4":
            #Edit transacyions
                transactions = manager.get_transactions()
                display_transactions(transactions)

                if transactions:
                    try:
                        index = int(input("Enter transaction number to edit: "))

                        if 1 <= index <= len(transactions):

                            transaction = transactions[index - 1]

                            print("\nLeave a field empty to keep its current value.")

                            new_type = input(f"Type ({transaction.transaction_type}): ").lower()
                            new_title = input(f"Title (3{transaction.title}): ")
                            new_amount = input(f"Amount ({transaction.amount}): ")
                            new_category = input(f"Category ({transaction.category}): ")
                            new_date = input(f"Date ({transaction.date}): ")

                            if new_type == "":
                                new_type = transaction.transaction_type

                            if new_type not in ["income", "expense"]:
                                print("Invalid transaction type!")
                                continue

                            if new_title == "":
                                new_title = transaction.title

                            if new_amount == "":
                                new_amount = transaction.amount

                            else:
                                try:
                                    new_amount = int(new_amount)

                                    if new_amount <= 0:
                                        print("Amount must be greater than zero!")
                                        continue

                                except ValueError:
                                    print("Invalid amount!")
                                    continue

                            if new_category == "":
                                new_category = transaction.category

                            if new_date == "":
                                new_date = transaction.date

                            manager.edit_transaction(
                                transaction,
                                new_type,
                                new_title,
                                new_amount,
                                new_category,
                                new_date
                            )

                            print("\nTransaction updated successfully!")

                        else:
                            print("Invalid transaction number!")

                    except ValueError:
                        print("Please enter a valid number!")
            elif sub_choice == "5":
                break

            else:
                print("Invalid choice! Please enter a number between 1 and 5.")


#in section 8 , after changed the expense_manager.py file and added th e total functions and count functions for count our transaction we added this code in main.py 

    elif choice == "3":

        while True:

            print("\n===== Financial Reports =====")
            print("1. Financial Summary")
            print("2. Expenses by Category")
            print("3. Income by Category")
            print("4. Largest Expense")
            print("5. Largest Income")
            print("6. Income vs Expenses Chart")
            print("7. Expenses by Category Chart")
            print("8. Income by Category Chart")
            print("9. Back to Main Menu")
            print("============================")
            report_choice = input("Enter your choice(1/9): ")

            if report_choice == "1":

                total_income = manager.get_total_income()
                total_expenses = manager.get_total_expenses()
                balance = manager.get_balance()
                income_count = manager.get_income_count()
                expense_count = manager.get_expense_count()

                print("\n===== Financial Summary =====")
                print(f"Total Income: {total_income:,}")
                print(f"Total Expenses: {total_expenses:,}")
                print(f"Balance: {balance:,}")
                print(f"Income Transactions: {income_count}")
                print(f"Expense Transactions: {expense_count}")
                print("============================")

            elif report_choice == "2":

                categories = get_transactions_by_category(
                    manager.transactions,
                    "expense"
                )

                display_category_report(
                    categories,
                    "Expenses by Category"
                )

            elif report_choice == "3":

                categories = get_transactions_by_category(
                    manager.transactions,
                    "income"
                )

                display_category_report(
                    categories,
                    "Income by Category"
                )

            elif report_choice == "4":

                transaction = get_largest_transaction(
                    manager.transactions,
                    "expense"
                )

                display_largest_transaction(
                    transaction,
                    "Largest Expense"
                )

            elif report_choice == "5":

                transaction = get_largest_transaction(
                    manager.transactions,
                    "income"
                )

                display_largest_transaction(
                    transaction,
                    "Largest Income"
                )

            elif report_choice == "6":

                show_income_expense_chart(manager.transactions)


            elif report_choice == "7":

                show_expenses_by_category_chart(manager.transactions)


            elif report_choice == "8":

                show_income_by_category_chart(manager.transactions)


            elif report_choice == "9":

                break

            else:
                print("Invalid choice! Please enter a number between 1 and 6.")

#after use module budget.py in main.py file after making the budget.py , we changed the number == 4 code to this
    elif choice == "4":

        while True:

            print("\n===== Budget Management =====")
            print("1. Set or Update Budget")
            print("2. View All Budgets")
            print("3. Check Category Budget")
            print("4. Back to Main Menu")
            print("=============================")

            budget_choice = input("Enter your choice: ")

            if budget_choice == "1":

                category = input("Enter category name: ").strip()

                if not category:
                    print("Category cannot be empty!")
                    continue

                while True:

                    try:
                        amount = int(input("Enter budget amount: "))

                        if amount > 0:
                            break

                        else:
                            print("Budget must be greater than zero!")

                    except ValueError:
                        print("Please enter a valid number!")

                set_budget(category, amount)

                print("Budget saved successfully!")

            elif budget_choice == "2":

                display_budgets(manager.transactions)

            elif budget_choice == "3":

                category = input("Enter category name: ").strip()

                status = get_budget_status(
                    manager.transactions,
                    category
                )

                if status is None:

                    print("No budget found for this category!")

                else:

                    print("\n===== Category Budget Status =====")
                    print(f"Category: {category}")
                    print(f"Budget: {status['budget']:,}")
                    print(f"Spent: {status['spent']:,}")
                    print(f"Remaining: {status['remaining']:,}")

                    if status["remaining"] < 0:
                        print("WARNING: Budget exceeded!")

                    elif status["remaining"] == 0:
                        print("Budget fully used!")

                    else:
                        print("Status: Within budget!")

                    print("================================")

            elif budget_choice == "4":
                break

            else:
                print("Invalid choice! Please enter a number between 1 and 4.")

    elif choice == "5":
        print("Thank you for using Personal Expense Manager!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 5.")
