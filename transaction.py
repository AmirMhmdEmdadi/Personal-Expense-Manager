#This file is the second stage of our money management project
#In this file we make a class that retain information such as (transaction type, title, amount, category, and date).
class Transaction:

    def __init__(self, transaction_type, title, amount, category, date):
        self.transaction_type = transaction_type
        self.title = title
        self.amount = amount
        self.category = category
        self.date = date

