from utils import books

def add_book():
    book_name = input("Enter Book Name: ").strip().upper()

    if book_name in books:
        books[book_name] += 1
    else:
        books[book_name] = 1

    print(f"Book '{book_name}' added successfully")