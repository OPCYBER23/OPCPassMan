# Password Manager (Python)

A simple command-line password manager written in Python.

This project allows users to:
- Store website credentials
- Encrypt passwords before storage
- View and decrypt saved passwords
- Manage credentials through a menu-based interface

---

## Features

- Password input hidden using `getpass`
- Basic ROT3-style password encryption
- Stores credentials in a local text file
- Menu-driven command-line interface
- Input validation for menu selections

---

## Technologies Used

- Python 3
- `getpass`
- `time`
- `os`

---

## How to Run

1. Ensure Python 3 is installed
2. Download or clone this repository
3. Open a terminal in the project directory
4. Run:

```bash
python OPCPassMan.py
```

---

## Important Notes

- `getpass` works correctly in a terminal or command-line environment
- `getpass` may not function properly inside some IDE consoles
- Passwords are stored locally in:
  
```text
passwords.txt
```

---

## Security Notes

This project uses a simple ROT3-style character shift for educational purposes only.

It is **not suitable for real-world password storage** because:
- encryption is weak
- passwords are stored locally
- no hashing or secure key management is implemented

In a production environment, stronger cryptographic methods such as:
- bcrypt
- Argon2
- AES encryption

would be recommended.

---

## Learning Outcomes

This project demonstrates:
- Python functions
- File handling
- Basic encryption concepts
- User input validation
- Command-line application development

---

## Author

OPCYBER23