#in section 10 we make this file to can financial Transaction Reporting

def get_transactions_by_category(transactions, transaction_type):

    categories = {}

    for transaction in transactions:

        if transaction.transaction_type == transaction_type:

            if transaction.category in categories:
                categories[transaction.category] += transaction.amount

            else:
                categories[transaction.category] = transaction.amount

    return categories


def get_largest_transaction(transactions, transaction_type):

    filtered_transactions = []

    for transaction in transactions:

        if transaction.transaction_type == transaction_type:
            filtered_transactions.append(transaction)

    if not filtered_transactions:
        return None

    largest = max(filtered_transactions, key=lambda transaction: transaction.amount)

    return largest


def display_category_report(categories, report_title):

    print(f"\n===== {report_title} =====")

    if not categories:
        print("No transactions found!")
        return

    for category, amount in categories.items():
        print(f"{category}: {amount:,}")

    print("==========================")


def display_largest_transaction(transaction, report_title):

    print(f"\n===== {report_title} =====")

    if transaction is None:
        print("No transactions found!")
        return

    print(f"Title: {transaction.title}")
    print(f"Amount: {transaction.amount:,}")
    print(f"Category: {transaction.category}")
    print(f"Date: {transaction.date}")
    print(f"Type: {transaction.transaction_type}")

    print("==========================")