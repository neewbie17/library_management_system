from utils import books, issued_books
from datetime import datetime

def calculate_fine(extra_days):

    fine = 0

    for day in range(1, extra_days + 1):
        fine += 10 * day

    return fine


def return_book():

    book_name = input("Enter Book Name to Return: ").strip().upper()

    if book_name in issued_books:

        record = issued_books[book_name]

        issue_date = record["issue_date"]
        allowed_days = record["days"]

        today = datetime.now()
        used_days = (today - issue_date).days

        extra_days = used_days - allowed_days

        if extra_days > 0:
            fine = calculate_fine(extra_days)
            print(f"Late Return! Fine = ₹{fine}")
        else:
            print("Book returned on time. No fine.")

        books[book_name] += 1
        del issued_books[book_name]

        print(f"'{book_name}' returned successfully")

    else:
        print("This book was not issued")