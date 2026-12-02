"""Bookstore_Management-system
This is a simple menu-driven bookstore management system with classes for Book, Customers, Order, and Inventory. 
It allows users to add books, manage customers, place orders, and view inventory.
It demonstrates object-oriented programming , modular programming, file handling, loops, conditional statements and exception handling.

Author: Abigail Wakio Maina
Student ID: GH1058527
Program: Bachelor of Science Data Science, AI and Digital Business.

(This is the main file that will be run by the user to interact with the bookstore management system.
It imports the necessary classes and provides menu_driven interface for the user to perform various operations.)"""


import bookstore_classes as bc
import bookstore_utils as bu
from datetime import date


def main():

    print("\n========== WELCOME TO THE BOOKSTORE MANAGEMENT SYSTEM! ==========\n")

    #load existing books from the CSV file 
    books = bu.load_books("books.csv")

    #initialize an empty list to store customers and orders
    customers = []
    orders = []


    #calculate the total number of books in the inventory
    total_books = 0
    for book in books:
        total_books += book.quantity


    #create the bookstore inventory object
    inventory = bc.Inventory("INV001", total_books, date.today(), low_stock_threshold = 5)



    #Keep the application running until the user chooses to exit
    while True:
        bu.display_menu()
        choice = bu.get_user_choice()

        if choice == '1':
            print("\n========== VIEW ALL BOOKS ==========")
            if len(books) == 0:
                print("No books are currently available in the bookstore.")
            else:
                for book in books:
                    book.display_book_details()

            print("==========================================================")


        elif choice == '2':
            print("\n========== ADD NEW BOOK ==========")
            title = input("Enter the book title: ").strip()
            author = input("Enter the book author: ").strip()
            isbn = input('Enter the book ISBN: ').strip()
            if not title or not author or not isbn:
                print("Error: Title, author and ISBN cannot be empty.")
            elif any(book.isbn == isbn for book in books):
                print("Error: A book with this ISBN already exists.")
            else:
                try:
                    price = float(input("Enter the book price: "))
                    quantity = int(input("Enter the book quantity: "))
                    if price <= 0 or quantity <= 0:
                        print("Error: Price and quantity must be positive numbers.")
                    else:
                        new_book = bc.Book(title, author, isbn, price, quantity)
                        books.append(new_book)
                        inventory.add_books(quantity) # update the inventory with the new book quantity.
                        inventory.last_updated = date.today() #update the last day the inventory was updated.
                        print("Book added successfully.")
                except ValueError:
                    print("Error: Please enter valid numeric values for price and quantity.")

            print("==========================================================")


        elif choice == '3':
            print("\n========== REGISTER A CUSTOMER ==========")
            customer_id = input("Enter customer ID: ").strip()
            name = input("Enter customer name: ").strip()
            email = input("Enter customer email: ").strip()
            if not customer_id or not name or not email:
                print("Error; Customer ID, name and email cannot be empty.")
            elif any(customer.customer_id == customer_id for customer in customers):
                print("Error: A customer with this ID already exists.")
            else:
                try:
                    balance = float(input("Enter customer balance: "))
                    if balance < 0:
                        print("Error: Balance cannot be a negative number.")
                    else:
                        new_customer = bc.Customer(customer_id, name, email, balance)
                        customers.append(new_customer)
                        print("Customer registered successfully.")
                except ValueError:
                    print("Invalid input. Please enter a valid numeric value.")

            print("==========================================================")



        elif choice == '4':
            print("\n========== PLACE AN ORDER ==========")
            if len(customers) == 0:
                print("Error: No customers are registered. Please register one first.")
            elif len(books) == 0:
                print("No books are currently available for ordering.")
            else:
                customer_id = input("Enter customer ID: ").strip()
                customer = None
                for item in customers:
                    if item.customer_id == customer_id:
                        customer = item
                        break
                if customer is None:
                    print("Customer not found.")
                else:
                    isbn = input("Enter book ISBN: ").strip()
                    selected_book = None
                    for book in books:
                        if book.isbn == isbn:
                            selected_book = book
                            break
                    if selected_book is None:
                        print("Book not found.")
                    else:
                        try:
                            quantity = int(input("Enter quantity to order: "))
                            if quantity <= 0:
                                print("Quantity must be a positive number.")
                            elif quantity > selected_book.quantity:
                                print("Insufficient stock available.")
                            else:
                                order_id = f"ORD" + str(len(orders) +1)
                                new_order = bc.Order(order_id, customer, selected_book, quantity, date.today(), "Pending")
                                total = new_order.calculate_total()
                                print(f"Total cost:  ${total:.2f}")
                                print(f"Customer balance: ${customer.balance:.2f}")
                                if total <= customer.balance:
                                    customer.make_payment(total)
                                    selected_book.quantity -= quantity
                                    inventory.total_books -= quantity
                                    inventory.last_updated = date.today()
                                    orders.append(new_order)
                                    print("Order placed successfully.")
                                else:
                                    print("Insufficient balance to place the order.")
                        except ValueError:
                            print("Invalid input. Please enter a valid numeric value for quantity.")
                                
            print("==========================================================")




        elif choice == '5':
            print("\n========== VIEW INVENTORY ==========")
            inventory.display_inventory()
            inventory.check_low_stock()
            print("Individual book stock levels; ")
            if len(books) == 0:
                print("Inventory is empty.")
            else:
                for book in books:
                    print(f"'{book.title}' by {book.author} - Quantity; {book.quantity}")
                for book in books:
                    book.check_availability() #checks availability of each book.

            print("==========================================================")


        elif choice == '6':
            print("Saving bookstore records and exiting the system...")
            bu.save_books(books, "books.csv")
            print("Thank you for using the Bookstore Management System. Goodbye! :)")
            break



if __name__ == "__main__":
    main()