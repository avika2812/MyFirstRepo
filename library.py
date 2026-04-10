books = []

def add_book(title, author):
    books.append({"title": title, "author": author, "available": True})
    print(f"Book '{title}' added.")

def show_books():
    if not books:
        print("No books in library.")
        return
    for i, book in enumerate(books, 1):
        status = "Available" if book["available"] else "Checked Out"
        print(f"{i}. {book['title']} by {book['author']} - {status}")

def checkout_book(title):
    for book in books:
        if book["title"].lower() == title.lower():
            if book["available"]:
                book["available"] = False
                print(f"'{title}' checked out.")
            else:
                print(f"'{title}' is already checked out.")
            return
    print("Book not found.")

def return_book(title):
    for book in books:
        if book["title"].lower() == title.lower():
            book["available"] = True
            print(f"'{title}' returned.")
            return
    print("Book not found.")

# Add some sample books
add_book("1984", "George Orwell")
add_book("Harry Potter", "J.K. Rowling")
add_book("The Alchemist", "Paulo Coelho")
add_book("The Hobbit", "J.R.R. Tolkien")   # new line added

# Simple menu
while True:
    print("\n1. Show Books\n2. Checkout\n3. Return\n4. Add Book\n5. Exit")
    choice = input("Choose: ")

    if choice == "1":
        show_books()
    elif choice == "2":
        checkout_book(input("Enter title: "))
    elif choice == "3":
        return_book(input("Enter title: "))
    elif choice == "4":
        add_book(input("Title: "), input("Author: "))
    elif choice == "5":
        print("Bye!")
        break
    else:
        print("Invalid choice.")