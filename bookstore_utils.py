# functions to run the user menu and get the user's choices in the system.

import csv
from bookstore_classes import Book


def display_menu():
    print("\n==========BOOKSTORE MANAGEMENT SYSTEM ==========")
    print("1. View all books")
    print("2. Add new book")
    print("3. Register a customer")
    print("4. Place an order")
    print("5. View inventory")
    print("6. Exit")


print("=========================================================")



def get_user_choice():
    choice = input("Please select an option (1-6): ")
    while choice not in ['1', '2', '3', '4', '5', '6']:
        print("Invalid choice. Please select a valid option.")
        choice = input("Please select an option (1-6): ")
    return choice




def save_books(books, filename = "books.csv"):
    try:
        with open(filename, "w", newline = "", encoding = "utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(['Title', 'Author', 'ISBN', 'Price', 'Quantity'])

            for book in books:
                writer.writerow([
                    book.title,
                    book.author,
                    book.isbn,
                    book.price,
                    book.quantity
                ])
        print("Books saved successfully.")

    except OSError as e:
        print(f"Error saving books: {e}")




def load_books(filename = "books.csv"):
    books = []
    try:
        with open(filename, "r", newline = "", encoding = "utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                book = Book(
                    row["Title"],
                    row["Author"],
                    row["ISBN"],
                float(row["Price"]),
                int(row["Quantity"])
                )
                books.append(book)
        print("Books loaded successfully.")
    except FileNotFoundError:
        print("The books file does not exist.")
    except (OSError, ValueError, KeyError) as e:
        print(f"Error loading books: {e}")
    return books 


display_menu()
choice = get_user_choice()
print(f"You selected: , {choice}")


#test_books = [Book ("Forty Rules of Love", "Elif Shafak", "978-00234", 15.99, 20),
#              Book ("The Calamity Club", "Jessie Burton", "977-0141", 12.99, 15)
#]
#save_books(test_books, "test_books.csv") #save the books into a seperate file to avoid overwriting the main books.csv file.



#loaded_books = load_books("test_books.csv") #load the books from the test_books.csv file to confirm that the save and load functions work correctly.
#print("Loaded books: ")
#for book in loaded_books:
  #  book.display_book_details()



#missing_books = load_books("missing_books.csv")

save_books([], "empty_books.csv")