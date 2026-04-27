# 🏧 ATM Simulation - Python Project

A simple ATM machine simulation built in Python with a modular file structure.
Each functionality is separated into its own file for clean, readable code.

---

## 📁 Project Structure

```
ATM-Simulation/
│
├── main.py         # Entry point — menu-driven infinite loop
├── auth.py         # PIN authentication (max 3 attempts)
├── account.py      # Shared account data (balance + transactions)
├── balance.py      # Display current balance
├── withdraw.py     # Withdraw money with validation
├── deposit.py      # Deposit money with validation
├── statement.py    # Mini statement / transaction history
└── README.md       # Project documentation
```

---

## ✅ Features

- 🔐 PIN Authentication (3 attempts before block)
- 💰 Display Balance
- 💸 Withdraw Money (multiples of 100 only)
- 💵 Deposit Money (max Rs. 1,00,000 per transaction)
- 📋 Transaction Statement with date & time
- 🔁 Infinite loop menu until user exits

---

## ▶️ How to Run

```bash
python main.py
```

> Default PIN is `1234`  
> Starting Balance is Rs. 10,000

---

## 🧠 Concepts Used

- Modular programming (separate files per function)
- `while True` infinite loop for menu
- Dictionary for shared state across modules
- Exception handling with `try/except`
- `datetime` module for transaction timestamps

---

## 👨‍💻 Author

**Nitish Kumar**  
AI/ML Student | CGC University, Mohali  
YouTube: [Nitish MindX](https://youtube.com/@NitishMindX)
