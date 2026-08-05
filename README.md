# Banking Management System

A feature-rich **Banking Management System** developed in **Python** using **Object-Oriented Programming (OOP)** principles. This console-based application simulates real-world banking operations with secure authentication, persistent data storage, transaction management, and account security mechanisms.

---

## Features
 
###  Account Management
- Create a new bank account
- Secure customer login
- View account summary
- Display all registered account holders

###  Banking Operations
- Deposit money
- Withdraw money
- Balance enquiry
- Fund transfer between accounts
- Simple interest calculation

###  Transaction Management
- Complete transaction history
- Mini statement (Last 5 transactions)
- Unique Transaction IDs
- Date & Time tracking

###  Security Features
- SHA-256 encrypted PIN/password storage
- Login authentication
- Account lock after three failed login attempts
- Manager authentication to unlock accounts
- Input validation for secure operations

###  Data Persistence
- Customer information stored in **accounts.json**
- Transaction records stored in **transaction_history.json**

---

#  Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- JSON
- Hashlib
- Datetime
- File Handling

---

#  Data Structures Used

- Dictionary
- List
- Set

---

#  Project Structure

```
Banking-Management-System/
│
├── main.py
├── accounts.json
├── transaction_history.json
├── PROJECT REPORT.pdf
├── README.md
└── screenshots/
```

---

# ⚙️ Modules Used

| Module | Purpose |
|---------|----------|
| json | Store customer and transaction data |
| hashlib | Encrypt customer PIN/password |
| datetime | Record transaction timestamps |

---

#  Functionalities

- Create Account
- Login
- Deposit Money
- Withdraw Money
- Balance Enquiry
- Transaction History
- Fund Transfer
- Interest Calculation
- Account Summary
- Mini Statement
- Display All Accounts
- Top 5 Customers by Balance
- Manager Account Unlock

---

#  Validations Implemented

- Unique account number
- Unique customer name
- Valid 10-digit mobile number
- 4-digit numeric PIN validation
- Password confirmation
- Positive deposit validation
- Positive withdrawal validation
- Sufficient balance verification
- Login authentication
- Three failed login attempts lock account
- Manager authentication for unlocking accounts

---

#  Exception Handling

The project handles multiple exceptions to improve reliability:

- FileNotFoundError
- JSONDecodeError
- ValueError

---

---

#  Concepts Demonstrated

- Object-Oriented Programming
- File Handling
- JSON Data Storage
- Password Encryption
- Dictionaries, Lists & Sets
- Exception Handling
- Data Validation
- Authentication & Authorization

---

#  Future Enhancements

- Graphical User Interface (Tkinter/PyQt)
- Web Application using Django/Flask
- MySQL/PostgreSQL Database Integration
- Email & SMS Notifications
- OTP-based Authentication
- Transaction Receipts (PDF)
- REST API Integration
- Admin Dashboard

---

#  Author

**Sri Shanmukha Vyshnavi Priya Gottipati**

B.Tech – Computer Science & Engineering(3rd year)

SASI Institute of Technology & Engineering (Autonomous)

Email: priya.gottipati24@sasi.ac.in


---

## ⭐ If you found this project useful, don't forget to star the repository!
