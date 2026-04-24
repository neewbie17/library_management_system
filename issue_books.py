from utils import books, issued_books
from datetime import datetime

def issue_book():

    book_name = input("Enter Book Name: ").strip().upper()

    if book_name in books and books[book_name] > 0:

        student = input("Enter Student Name: ").strip()
        days = int(input("Issue for how many days?: "))

        issue_date = datetime.now()

        issued_books[book_name] = {
            "student": student,
            "issue_date": issue_date,
            "days": days
        }

        books[book_name] -= 1

        print(f"\nBook '{book_name}' issued to {student}")
        print(f"Return within {days} days to avoid fine")

    else:
        print("Book not available")