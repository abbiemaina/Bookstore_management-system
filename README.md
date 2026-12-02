 # Bookstore_management-system
MY PYTHON PROJECT

## 1. Project Overview
The Bookstore Management System is a Python-based application designed to support the daily operations of a physical bookstore.
The system provides a simple way to manage book records, register new customers process orders and viev & monitor inventory.

The application allows the user to view and add books, register customers, place orders and view the available stock.
It also incorporates automatic inventory updates and customer balance deductions once orders are placed successfully.

This project was developed using object-oriented programming principles, with classes and methods used to organise the different components of this system.
CSV file handling is also implemented to store book records and maintain updated inventory information.


## 2. Key Features
This bookstore system provides the following functionalities:
A. View all books: This displays all available books and their details, including title, author, ISBN, price and quantity

B. Add new book: Allows user to add new books by entering the required book information.

C. Register Customer: Enables the users of the system to register new customers by providing thr necessary information including customer ID, name, email and account balance.

D. Place an Order: Allows registered customers to purchase available books. 
The system calculates the total cost, checks stock availability and verifies the customers' account balance.

E. View Inventory: Displays inventory information including available books and their stock quantities.

F. Exit application: Saves existing books records, thanks the user for using the system then finally exits the system.


## 3. Technologies Used
The project was developed using the folllowing tools:
Python: The primary programming language used to develop the application.

CSV: (Comma Seperated Values) this is used for storing book information and records while maintaining inventory data

Visual Studio Code: Used as the development coding environment for writing, running and testing the application

Git and Github: Used for project tracking and publishing the source code.


## 4. Project Structure
The project is organised into multiple python modules to improve code readability and organisation with comments as well
###FILE                                                                  ###DESCRIPTION
main.py                           -                                   contains the main program, and the application logic of the system.
bookstore_classes.py              -                                   defines the classes and methods used to manage them.
bookstore_utils.py                -                                   contains utility functions used by the system including operations that support CSV file handling. 
test_bookstore.py                 -                                   contains test cases used to verify functionality of the classes, methods and utilities.
books.csv                         -                                   stores books records including books details and available stock quantities.
README.md                         -                                   provides the projects' documentation, setup and usage information briefly.



## 5. Installation and Setup
To run this application successfully, the following are the requirements:
Python 3 installed on your computer.
A code editor or terminal
Git for cloning the Github repostitory.

### Steps to setup the project
a. Clone the github repository from github or download the project files
b. Open the project folder in VS Code or your preferred code editor
c. Ensure all the files are on the same project file
d. Ensure Python is correctly installed and accessible from your terminal



## 6. How to Run the Application
Once the setup is done:
1 Open the project folder in VS Code
2 Open a new terminal
3 Execute the following command:
        (python3 main.py)
        this will display the application menu and allows user to select from available options.



## 7. Example Usage
The following example demonstrates how the system handles a customer order:
1 Launch the application using (python3 main.py)
2 Select option 3 to register a new customer
3 Enter required customer information
4 Select option 4 to place an order
5 Enter the customer you just registered ID and the requested book info prompted
6 The system checks availability of the selected book and verifies whether the customer balance is sufficient.
7 Once order is completed successfully the quantity of the ordered book is deducted from available book stock and the balance of the customer is reduced by total of the order.



## 8. Key Functionalities and Data Handling
OBJECT ORIENTED PROGRAMMING
The application uses classes and objects to represent the different components of the bookstore They include:

Book: Manages book information, pricing and stock quantities
Customer: manages customer information, purchase history and account balance.
Order: handles order details, books selections, total calculations and order status
Inventory: manages book stock, inventory information and stock updates.


Each class contains methods responsible for perfomring specific operations, helping to better the application.

INVENTORY MANAGEMENT
The system allows user to monitor available books and their quantities.
When an order is placed successfully the quantity of the book bought is automatically reduced.
Updated book info is saved in the books.csv file

CUSTOMER ACCOUNT MANAGEMENT
The system maintains customer information and account balances.
When a customer successfully places an order the total purchase amount is deducted from the available balances.

FILE HANDLING
CSV file operations have been implemented in this application to read and update book records.
This allows changes made to book information and inventory quantities to be saved in that file

CONTROL STRUCTURES AND EXCEPTION HANDLING
The applicarion used loops and conditional statements to control program execution validate inputs and run different operarions.
Exception handling is also shown to handle invalid inputs and prevent unexpected errors


## 9. Testing
The project was tested to verify functionality of the individual classes methods, utitlities, and the main application
(example screenshots will be provided on the project report)
the tests included:
. Testing individual class methods
. Testing customer registration
. Testing order calculations and balance dedusctions
. Testing the main menu operations and application termination.

The testing process helped to identify and resolve errors on the go ensuring the application functions interconnectedly as expected


AUTHOR: Abigail Wakio Maina

PROJECT: Bookstore Management System

PROGRAMMING LANGUAGE: Python