
# Charts for Personal Expense Manager

from matplotlib.figure import Figure


def show_income_expense_chart(transactions):

    total_income = 0
    total_expenses = 0

    for transaction in transactions:

        if transaction.transaction_type == "income":
            total_income += transaction.amount

        elif transaction.transaction_type == "expense":
            total_expenses += transaction.amount

    labels = ["Income", "Expenses"]
    values = [total_income, total_expenses]

    fig = Figure(figsize=(8, 5))

    ax = fig.add_subplot(111)

    ax.bar(labels, values)

    ax.set_title("Income vs Expenses")
    ax.set_xlabel("Transaction Type")
    ax.set_ylabel("Amount")

    ax.ticklabel_format(axis="y", style="plain")

    fig.tight_layout()

    return fig


def show_expenses_by_category_chart(transactions):

    categories = {}

    for transaction in transactions:

        if transaction.transaction_type == "expense":

            if transaction.category in categories:
                categories[transaction.category] += transaction.amount

            else:
                categories[transaction.category] = transaction.amount

    fig = Figure(figsize=(8, 5))
    ax = fig.add_subplot(111)

    if not categories:
        ax.text(
            0.5, 0.5,
            "No expenses found!",
            horizontalalignment="center",
            verticalalignment="center",
            transform=ax.transAxes
        )
        ax.set_axis_off()

    else:
        labels = list(categories.keys())
        values = list(categories.values())

        ax.bar(labels, values)

        ax.set_title("Expenses by Category")
        ax.set_xlabel("Category")
        ax.set_ylabel("Amount")

        ax.ticklabel_format(axis="y", style="plain")
        ax.tick_params(axis="x", labelrotation=45)

    fig.tight_layout()

    return fig


def show_income_by_category_chart(transactions):

    categories = {}

    for transaction in transactions:

        if transaction.transaction_type == "income":

            if transaction.category in categories:
                categories[transaction.category] += transaction.amount

            else:
                categories[transaction.category] = transaction.amount

    fig = Figure(figsize=(8, 5))
    ax = fig.add_subplot(111)

    if not categories:
        ax.text(
            0.5, 0.5,
            "No income found!",
            horizontalalignment="center",
            verticalalignment="center",
            transform=ax.transAxes
        )
        ax.set_axis_off()

    else:
        labels = list(categories.keys())
        values = list(categories.values())

        ax.bar(labels, values)

        ax.set_title("Income by Category")
        ax.set_xlabel("Category")
        ax.set_ylabel("Amount")

        ax.ticklabel_format(axis="y", style="plain")
        ax.tick_params(axis="x", labelrotation=45)

    fig.tight_layout()

    return fig
