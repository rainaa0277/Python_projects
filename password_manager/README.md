# 🔐 Python Password Manager

A command-line password manager built using Python to manage application credentials through a structured nested dictionary.

This project is part of my hands-on Python learning journey, focused on building practical applications while strengthening core programming concepts such as dictionaries, loops, functions, conditional logic, exception handling, and file handling.

## 🚀 Features

- **Add Credentials:** Store usernames and passwords for different applications.
- **View Credentials:** Display saved applications, usernames, and unique account IDs.
- **Search Credentials:** Search for accounts using usernames.
- **Update Credentials:** Update username, password, or both.
- **Delete Credentials:** Remove an account using its unique ID.
- **Unique Account IDs:** Generate UUIDs for individual credential records.
- **Hidden Password Input:** Use `getpass` to prevent passwords from being displayed while entering them.
- **Application Logging:** Maintain application activity logs for debugging and monitoring.

## 🏗️ Data Structure

The application uses nested Python dictionaries to organize credentials.

```python
vault_details = {
    "google": {
        "uuid-101": {
            "username": "rish",
            "password": "dummy123"
        },
        "uuid-102": {
            "username": "work",
            "password": "dummy456"
        }
    },
    "reddit": {
        "uuid-103": {
            "username": "romeo",
            "password": "dummy789"
        }
    }
}
```

**Structure:**

- Outer dictionary key: Application name
- Inner dictionary key: Unique Account ID (UUID)
- Inner dictionary value: Username and password

This structure allows multiple accounts to be maintained under the same application.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Dictionaries | Credential storage and management |
| UUID | Unique account identification |
| getpass | Hidden password input |
| Logging | Application activity and debugging |
| OS | Directory management |

## 📂 Project Structure

```text
Password_Manager/
│
├── main.py
├── logs/
│   └── vault.log
├── README.md
└── .gitignore
```

## ⚙️ Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/rainaa0277/Python_projects.git
cd Password_Manager
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

### 4. Run the application

```bash
python main.py
```

## 📋 Application Menu

```text
1. Add credentials
2. View credentials
3. Search
4. Update
5. Delete
6. Exit
```

## 📚 Learning Objectives

Through this project, I am practising:

- Nested dictionaries and dictionary methods (`get()`, `items()`, `pop()`).
- Iteration through nested data structures.
- Conditional statements and control flow.
- Functions and modular programming.
- UUID generation.
- Logging and application monitoring.
- Secure password input using `getpass`.
- CRUD operations.

## 🗺️ Future Enhancements

- [ ] JSON-based persistent credential storage.
- [ ] Master password authentication.
- [ ] Password hashing and secure key derivation.
- [ ] AES-256-GCM encryption and decryption.
- [ ] SQLite database integration.
- [ ] Improved input validation and exception handling.
- [ ] Flask or Streamlit user interface.
- [ ] LLM-powered assistant for password vault management.

## ⚠️ Security Disclaimer

**This is currently a learning project and is not production-ready.**

Credentials are stored in plaintext in application memory. Password input is hidden using `getpass`, but this does not encrypt stored credentials.

Do not use real or sensitive passwords with the current implementation.

Encryption, authentication, and persistent secure storage are planned enhancements.

---

*Built as a practical Python project to strengthen programming fundamentals and gradually explore secure application development.*