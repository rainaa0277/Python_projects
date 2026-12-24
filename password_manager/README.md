# 🔐 Python Password Manager

A beginner-friendly Python project to build a command-line password manager using **Python dictionaries, UUIDs, functions, and logging**.

The goal of this project is to understand how credentials can be organized, managed, and eventually stored securely through practical Python development.

## 🎯 Project Overview

The Password Manager allows users to manage credentials for multiple applications through a command-line interface.

Each application can have multiple accounts, and every account is assigned a unique ID.

### Data Structure

The project uses nested Python dictionaries to organize account information.

```python
vault_details = {
    "gmail": {
        "account_id_1": {
            "username": "user@gmail.com",
            "password": "********"
        },
        "account_id_2": {
            "username": "work@gmail.com",
            "password": "********"
        }
    },
    "github": {
        "account_id_3": {
            "username": "github_user",
            "password": "********"
        }
    }
}
```

## 🚀 Features

### Implemented

- **Add Account:** Store credentials for different applications.
- **Unique Account IDs:** Generate unique identifiers using Python's `uuid` module.
- **Duplicate Validation:** Prevent duplicate usernames within the same application.
- **View Accounts:** Display saved application credentials with masked passwords.
- **Application Logging:** Track application events using Python's built-in `logging` module.
- **Log Management:** Store logs in a dedicated `logs/` directory.

### Planned Features

- Search accounts by username or application.
- Update existing account credentials.
- Delete individual accounts.
- Persistent storage using JSON.
- Master password authentication.
- Password encryption and decryption.
- SQLite database integration.
- Graphical interface using Flask or Streamlit.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Dictionaries | Nested credential storage |
| UUID | Unique account identification |
| Logging | Application event tracking |
| OS | Directory management |

## 📁 Project Structure

```text
password_manager/
│
├── main.py
│
├── logs/
│   └── vault.log
│
└── README.md
```

## ⚙️ Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/rainaa0277/Python_projects.git
```

### 2. Navigate to the project directory

```bash
cd password_manager
```

### 3. Run the application

```bash
python main.py
```

## 💻 Application Menu

```text
1. Add credentials
2. View saved credentials
3. Exit
```

## 📚 Learning Objectives

This project is being developed incrementally to strengthen practical Python programming skills.

Key concepts explored:

- Nested dictionaries and data organization.
- Dictionary traversal using `.items()`.
- Conditional statements and loops.
- Functions and modular programming.
- UUID-based identification.
- Input validation and duplicate checking.
- Python logging and debugging.
- File handling and data persistence.
- Fundamentals of authentication and encryption.

## 🔒 Security Disclaimer

**This is currently a learning project, not a production-ready password manager.**

Credentials are currently stored in plaintext in application memory. Encryption, secure master password handling, and persistent secure storage are planned for future development.

Do not use real passwords with the current implementation.

## 🗺️ Development Roadmap

The project will evolve through the following stages:

1. Basic credential management (CRUD).
2. Persistent storage using JSON.
3. Master password authentication.
4. Password encryption and decryption.
5. Database integration using SQLite.
6. User interface development.
7. Additional password security features.

---

**Status:** 🚧 Work in Progress

*Built as a hands-on Python learning project, with a focus on understanding the fundamentals before introducing advanced concepts.*