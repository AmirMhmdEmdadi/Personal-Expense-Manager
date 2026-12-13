#this is third file of our monet management system
#in this file we can store transactions,manage various transactions, and handle them just like someone in charge. 

from storage import save_transactions, load_transactions
from transaction import Transaction


class ExpenseManager:

    def __init__(self):

        self.transactions = []

        data = load_transactions()

        for item in data:

            transaction = Transaction(
                item["transaction_type"],
                item["title"],
                item["amount"],
                item["category"],
                item["date"]
            )

            self.transactions.append(transaction)


    def add_transaction(self, transaction):
        self.transactions.append(transaction)
        save_transactions(self.transactions)


    def get_transactions(self):
        return self.transactions


    def search_transactions(self, keyword):

        results = []

        for transaction in self.transactions:
            if keyword.lower() in transaction.title.lower():
                results.append(transaction)

        return results


    def remove_transaction(self, transaction):
        self.transactions.remove(transaction)
        save_transactions(self.transactions)


    def edit_transaction(self, transaction, transaction_type, title, amount, category, date):

        transaction.transaction_type = transaction_type
        transaction.title = title
        transaction.amount = amount
        transaction.category = category
        transaction.date = date

        save_transactions(self.transactions)


    def get_total_income(self):

        total = 0

        for transaction in self.transactions:
            if transaction.transaction_type == "income":
                total += transaction.amount

        return total


    def get_total_expenses(self):

        total = 0

        for transaction in self.transactions:
            if transaction.transaction_type == "expense":
                total += transaction.amount

        return total


    def get_balance(self):

        return self.get_total_income() - self.get_total_expenses()


    def get_income_count(self):

        count = 0

        for transaction in self.transactions:
            if transaction.transaction_type == "income":
                count += 1

        return count


    def get_expense_count(self):

        count = 0

        for transaction in self.transactions:
            if transaction.transaction_type == "expense":
                count += 1

        return count