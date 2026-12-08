# ATM Simulator (Python)

A simple command-line **ATM Simulator** built in Python that supports PIN authentication, balance inquiry, cash deposits, withdrawals, and transaction history tracking.

---

## Features

- **PIN Verification:** Allows up to 3 attempts to enter the correct PIN (`1234`) before blocking the card.
- **Interactive Menu:** Continuous loop menu until the user selects Exit.
- **Check Balance:** Displays the current available account balance (starting balance: `10000`).
- **Deposit Money:** Validates positive amounts and updates the account balance.
- **Withdraw Money:** Checks for valid amounts and prevents overdrafts if the withdrawal exceeds the current balance.
- **Transaction History:** Records all deposits and withdrawals during the session and prints them upon exit.

---

## Prerequisites

- Python 3.x installed on your system.

---

## How to Run

1. Save the Python code as `atm_simulator.py`.
2. Open your terminal or command prompt in the project directory.
3. Run the script:
   ```bash
   python atm_simulator.py

   Welcome to ATM Simulator
ENTER ATM PIN: 1234

Login Successful

===============ATM MENU=================
1. Check Balance
2. Deposit
3. Withdraw
4. Exit
=================================================
Enter your choice: 2
Enter Deposit amount: 2000
Money deposited Successfully!
New balance: 12000

===============ATM MENU=================
1. Check Balance
2. Deposit
3. Withdraw
4. Exit
=================================================
Enter your choice: 4

Thank you!

Transaction History
Deposit 2000

atm-simulator/
├── atm_simulator.py   # Main Python script
└── README.md          # Project documentation
