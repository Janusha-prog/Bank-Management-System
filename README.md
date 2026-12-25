
#  Bank Management System Using Python

##  Project Overview

The **Bank Management System** is a beginner-friendly, menu-driven Python application that simulates basic banking operations. It allows users to create bank accounts, deposit money, withdraw money, view account details, update personal information, and delete accounts.

The project is developed using **Python Object-Oriented Programming (OOP)** concepts and JSON file handling to store and manage customer information.

##  Features

The application provides the following functionalities:

1. **Create Account**
   - Register a new bank account.
   - Collect customer details such as name, age, email, and PIN.
   - Automatically generate a unique account number.
   - Initialize the account balance to zero.
   - Validate minimum age and PIN length.

2. **Deposit Money**
   - Authenticate users using their account number and PIN.
   - Deposit money into their account.
   - Restrict deposits to ₹10,000 per transaction.

3. **Withdraw Money**
   - Authenticate users before withdrawal.
   - Check the available account balance.
   - Prevent withdrawals exceeding the available balance.

4. **Show Account Details**
   - Display customer information after account authentication.

5. **Update Account Details**
   - Update name, age, email, and PIN.
   - Allow users to retain existing information by leaving fields unchanged.

6. **Delete Account**
   - Authenticate the customer.
   - Ask for confirmation before deleting the account.

##  Technologies Used

- **Programming Language:** Python
- **Data Storage:** JSON
- **Modules:**
  - `json` – To store and retrieve account information.
  - `random` – To generate random account numbers.
  - `string` – To access letters, digits, and special characters.
  - `pathlib` – To check whether the JSON database file exists.

##  Python Concepts Used

### 1. Object-Oriented Programming (OOP)

| Concept | Implementation |
|---|---|
| Class | `Bank` class |
| Object | `user = Bank()` |
| Class Variables | `database`, `data` |
| Class Methods | `__update()`, `__generateAccountNo()` |
| Instance Methods | `Createaccount()`, `Deposit()`, `Withdraw()`, etc. |
| Encapsulation | Double underscore methods (`__update`, `__generateAccountNo`) |

**Note:** The project uses encapsulation through name-mangled methods. It does not currently implement inheritance or polymorphism.

### 2. Functions and Methods

The project contains the following methods:

| Method | Description |
|---|---|
| `Createaccount()` | Creates a new customer account. |
| `Deposit()` | Deposits money into an account. |
| `Withdraw()` | Withdraws money from an account. |
| `Showdetails()` | Displays account information. |
| `Updatedetails()` | Updates customer information. |
| `Deleteaccount()` | Deletes an existing account. |
| `__update()` | Saves account information into the JSON file. |
| `__generateAccountNo()` | Generates a random account number. |

### 3. Python Fundamentals

- Conditional Statements (`if`, `else`)
- Loops (`for`)
- Dictionaries
- Lists
- List Comprehensions
- String Manipulation
- Type Conversion (`int()`, `str()`)
- User Input (`input()`)
- Exception Handling (`try`, `except`)
- File Handling (`open()`)
- JSON Serialization and Deserialization
- Class Methods and Instance Methods
- Random Number and Character Generation

##  Project Structure

Bank-Management-System/
│
├── main.py
├── data.json
└── README.md

- `main.py` – Contains the Bank class and all banking operations.
- `data.json` – Stores customer account information.
- `README.md` – Project documentation.

##  How to Run the Project

**Step 1:** Clone the repository.

git clone <your-repository-url>

**Step 2:** Navigate to the project directory.

cd Bank-Management-System

**Step 3:** Run the Python program.

python main.py

**Step 4:** Select an operation from the menu.


Press 1 for creating an account
Press 2 for depositing money
Press 3 for withdrawing money
Press 4 for account details
Press 5 for updating details
Press 6 for deleting your account


##  Data Storage

Customer information is stored in a JSON file (`data.json`).

The project uses:
- `json.loads()` to convert JSON data into Python objects.
- `json.dumps()` to convert Python objects into JSON strings.
- File handling to read and write customer records.

This allows account information to persist even after the program is closed.

##  Learning Outcomes

Through this project, I practised:

- Implementing Object-Oriented Programming concepts in Python.
- Understanding classes, objects, class methods, and instance methods.
- Working with lists and dictionaries.
- Performing CRUD operations (Create, Read, Update, Delete).
- Handling JSON files for persistent data storage.
- Implementing basic authentication and input validation.
- Organizing Python code into reusable methods.


**Project Type:** Python | Object-Oriented Programming | Beginner Level

**Author:** Janusha
