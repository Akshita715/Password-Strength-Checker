# 🔐 Password Strength Checker

A Python-based Password Strength Checker that evaluates how secure a password is by checking multiple security criteria such as length, uppercase letters, lowercase letters, numbers, and special characters.

The program classifies passwords as **Weak**, **Medium**, or **Strong** and provides suggestions to improve password security.

---

## 📌 Features

- Checks password length
- Detects uppercase letters
- Detects lowercase letters
- Detects numbers
- Detects special characters
- Classifies password as Weak, Medium, or Strong
- Provides suggestions to improve password strength
- User-friendly command-line interface
- Built using Python Standard Library

---

## 🛠️ Technologies Used

- Python 3
- Regular Expressions (`re` module)

---

## 📂 Project Structure

```
Password-Strength-Checker/
│
├── password_checker.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 🚀 How to Run

### Clone the repository

```bash
git clone https://github.com/Akshita715/Password-Strength-Checker.git
```

### Go to the project folder

```bash
cd Password-Strength-Checker
```

### Run the application

```bash
python password_checker.py
```

---

## 🔍 Password Evaluation Criteria

| Criteria | Status |
|----------|--------|
| Minimum 8 characters | ✅ |
| Uppercase letter | ✅ |
| Lowercase letter | ✅ |
| Number | ✅ |
| Special character | ✅ |
| Bonus for 12+ characters | ✅ |

---

## 📊 Password Strength Levels

| Score | Strength |
|-------|----------|
| 0–2 | Weak |
| 3–4 | Medium |
| 5–6 | Strong |

---

## 💻 Example Output

```text
=========================================
        PASSWORD STRENGTH CHECKER
=========================================

Enter your password: Password123@

Password Strength : Strong

Excellent! Your password is highly secure.

Check another password? (y/n): n

Thank you for using Password Strength Checker.
```

---

## 🎯 Future Improvements

- GUI Version using Tkinter
- Password Generator
- Password History
- Common Password Detection
- Password Entropy Calculation

---

## 👩‍💻 Author

**Akshita Joshi**

GitHub: https://github.com/Akshita715

---

## 📜 License

This project is intended for educational and learning purposes.