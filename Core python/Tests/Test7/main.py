from book import *

while True:

    print("\n----- BOOK MANAGEMENT SYSTEM -----")
    print("1. Add Book")
    print("2. Remove Book")
    print("3. display Books")
    print("4. search Book")
    print("5. Exit")

    ch = input("Enter your choice:")

    if ch == '1':
        add_book()
    elif ch == '2':
        delete_book()
    elif ch == '3':
        display_books()
    elif ch == '4':
        search_book()
    else:
        print("Please enter a valid choice")