from utils import books

def show_book():
    print("\nAvailable Books")

    if len(books) == 0:
        print("No books available")
    else:
        for name, qty in books.items():
            print(f"{name}  -->  Quantity: {qty}")