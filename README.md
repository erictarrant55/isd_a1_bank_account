# Intermediate Software Development Automated Teller Project

This project will be developed over the course of several assignments.  Each assignment will build on the work done in the previous assignment(s). Ultimately, an entire system will be created to manage bank transactions for clients who have one or more bank accounts.

## Author

Eric Tarrant
Student Number: 0440487

# Assignment 1

# Assignment 1

For assignment 1, I created the foundation classes for RRC's Yarrow-Mullein Bank. The focus was classes, encapsulation (private attributes with public properties) and unit test planning.

# Features Within assignment 1

1. `AccountStatus` enumeration for the statuses of a bank account
2. `BankAccount` class with an account id, balance, owner and status
3. Can deposit, withdraw or update the balance of a bank account
4. A bank account can't be created with an account id of zero or less
5. Deposits and withdrawals can't use a negative amount, and a withdrawal can't be more than the balance
6. `Client` class with a client id, name and email address
7. A client can't be created with a client id of zero or less or with an empty name (whitespace is trimmed before checking)
8. Email addresses are validated and normalized using the `email-validator` module, with the deliverability check turned off
9. Both classes have a `__str__` method

# String formats within assignment 1

BankAccount : Account Number: 20019 Balance: $6,764.67
Client : Pete Zahut [1010] - <pzahut@yarrow-mullein.ca>

# Testing within assignment 1

Unit tests for

# Assignment 2

For assignment 2, I continued to build on the Bank Account class.

# Features within assignment 4

1. Abstract Transaction class holding the ID, amount, status and source account
2. BankTransferTransaction moves money from a source account to a target account
3. CreditCardTransaction withdraws money from an account using an authorization code
4. Transactions start as pending and become processed or failed after process is called
5. A transaction fails if an account is not active, the amount plus fees is more than the balance, or (for credit card) the authorization code is blank
6. TransactionStatus enumeration for the transaction statuses
7. Unit tests for both transaction types and the status enumeration

# Fees within assignment 2

Bank transfer : the greater of $1.00 or 0.7% of the amount
Credit card : 2% of the amount

# Assignment 3

For assignment 3, I added design patterns section to the transaction classes. The Strategy Pattern now handles fees, and the Observer Pattern lets other objects know when a transaction has been processed.

# Features Within assignment 3

1. FeeStrategy interface with a get_fee method
2. PercentageFeeStrategy charges a percentage of the amount
3. BasePercentageFeeStrategy charges the base fee or the percentage, whichever is greater
4. Transactions can have a fee strategy set at runtime with set_fee_strategy, so the fee logic was removed from the transaction subclasses
5. If no fee strategy is set, the fees are 0.0
6. EventListener interface with an update method
7. LoggingListener prints the transaction details to the console when a transaction is processed
8. Event class that keeps a list of listeners and notifies them
9. Transactions have a processed_event (accessed through on_processed) that is raised when the transaction is successfully processed
10. design_patterns.py demonstrates both patterns
11. Unit tests for the new classes

# Assignment 4

For assignment 4, I created an visual for the application using Pyside6 for RRC's Yarrow-Mullein Bank. Clients can be looked up and money can be deposited or withdrawn.

# Features Within assignment 4

1. Search for a client
2. Can view all the clients info being : Name, email and information within accounts.
3. Can double click any account to open the transaction dialog
4. Use menu actions to clear windows, exit and view the about dialog
5. Deposits and withdraws can happen upon input validation

# Clients withinin program

Client ID 1001 : Eric Tarrant
Client ID 1002 : Oliver Sykes
Client ID 1003 : Corey Taylor
Client ID 1004 : Viggo Bjorck (Will win the calder in the NHL this year, the best jet)

# Assignment 5

In assignment 5, I created a .exe installer file for the the Yarrow-Mullein Bank Account Manager.

# Features

- Install the bank account manager to any pc
- Customizable installation
- Can view different licenses

# What I learned

- How to create installers
- how to use pyinstaller
- How to use Sphinx
- The different types of installation text
- Being able to create a live server of documentation
- How to generate docs for the live server

# Thank You

Thank you for teaching the course Michael, I had a great time and learned a lot!

Have a Great Break!
