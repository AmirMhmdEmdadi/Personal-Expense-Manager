#in section 8 we make this file that name storage.py in out project folder
#in this file we write the code to for permanent storage of data
import json
import os


DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "transactions.json")


def save_transactions(transactions):

    os.makedirs(DATA_DIR, exist_ok=True)

    data = []

    for transaction in transactions:
        data.append({
            "transaction_type": transaction.transaction_type,
            "title": transaction.title,
            "amount": transaction.amount,
            "category": transaction.category,
            "date": transaction.date
        })

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def load_transactions():

    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data