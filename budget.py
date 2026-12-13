#in section 11 we make this file to manage our budget

import json
import os


BUDGET_DIR = "data"
BUDGET_FILE = os.path.join(BUDGET_DIR, "budgets.json")


def load_budgets():

    if not os.path.exists(BUDGET_FILE):
        return {}

    with open(BUDGET_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_budgets(budgets):

    os.makedirs(BUDGET_DIR, exist_ok=True)

    with open(BUDGET_FILE, "w", encoding="utf-8") as file:
        json.dump(budgets, file, indent=4, ensure_ascii=False)


def set_budget(category, amount):

    budgets = load_budgets()

    budgets[category] = amount

    save_budgets(budgets)


def get_category_expenses(transactions, category):

    total = 0

    for transaction in transactions:

        if transaction.transaction_type == "expense" and transaction.category.lower() == category.lower():
            total += transaction.amount

    return total


def get_budget_status(transactions, category):

    budgets = load_budgets()

    if category not in budgets:
        return None

    budget = budgets[category]

    spent = get_category_expenses(transactions, category)

    remaining = budget - spent

    return {
        "budget": budget,
        "spent": spent,
        "remaining": remaining
    }


def display_budgets(transactions):

    budgets = load_budgets()

    if not budgets:
        print("\nNo budgets have been set!")
        return

    print("\n===== Budget Report =====")

    for category, budget in budgets.items():

        spent = get_category_expenses(transactions, category)

        remaining = budget - spent

        print(f"\nCategory: {category}")
        print(f"Budget: {budget:,}")
        print(f"Spent: {spent:,}")
        print(f"Remaining: {remaining:,}")

        if remaining < 0:
            print("WARNING: Budget exceeded!")

        elif remaining == 0:
            print("Budget fully used!")

        else:
            print("Status: Within budget!")

    print("\n========================")