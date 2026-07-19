<div align="center">

# -- ! Personal Journal Manager ! --
### *Console-Based Journal Application with File Handling & OOP*

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![OOP](https://img.shields.io/badge/OOP-Class%20Based-FF6F00?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![File Handling](https://img.shields.io/badge/File%20Handling-Read%2FWrite-4CAF50?style=for-the-badge&logo=files&logoColor=white)](https://www.python.org/)
[![Console](https://img.shields.io/badge/Console-Interactive%20CLI-9C27B0?style=for-the-badge&logo=windowsterminal&logoColor=white)](https://www.python.org/)

<br/>

> *"A journal is a conversation with yourself — code is just how we keep it safe."*

</div>

---

## 📋 Table of Contents

- [📌 Overview](#-overview)
- [🎯 Problem Statement](#-problem-statement)
- [✨ Key Features](#-key-features)
- [🏗️ Project Structure](#️-project-structure)
- [🔄 Project Workflow](#-project-workflow)
- [🗂️ Class & Method Breakdown](#️-class--method-breakdown)
- [🛠️ Tech Stack](#️-tech-stack)
- [📈 Results & Insights](#-results--insights)
- [🏆 Advantages](#-advantages)
- [📄 License](#-license)
- [👤 Author](#-author)
- [🔗 Project Resources](#-project-resources)

---

## 📌 Overview

The **Personal Journal Manager** is a console-based Python application that lets users create, view, search, and delete personal journal entries using file handling and object-oriented programming. The program presents a menu-driven interface that runs continuously until the user chooses to exit.

This project is designed to:
- Strengthen understanding of Python **file handling** (`x`, `a`, `r`, `w` modes)
- Practice **object-oriented programming** with classes and methods
- Apply **exception handling** for robust, error-safe execution
- Build a persistent, menu-driven CLI application

---

## 🎯 Problem Statement

> **Objective:** Build a console-based journal manager that stores dated entries in a text file, and allows the user to add, view, search, and delete them.

You are building a simple personal journaling utility. The program must accept user choices from a menu and execute the corresponding task — creating a journal file if it doesn't exist, appending new dated entries, displaying all saved entries, searching entries by keyword or date, or clearing all entries.

| 📂 Feature | 📄 Type | 🔍 Description |
|------------|---------|----------------|
| Journal File Creation | File I/O | Creates `journal.txt` on first run |
| Add Entry | File I/O | Appends a dated entry to the file |
| View Entries | File I/O | Reads and displays all saved entries |
| Search Entry | File I/O | Finds entries matching a keyword or date |
| Delete Entries | File I/O | Clears all entries with confirmation |

The goal is to demonstrate **practical file handling and OOP concepts** through a clean, menu-driven interactive program.

---

## ✨ Key Features

| Feature | Description |
|--------|-------------|
| 🔁 **Infinite Menu Loop** | Program runs continuously until user selects Exit |
| 📝 **Add Dated Entries** | Every entry is timestamped with the current date |
| 👀 **View All Entries** | Prints the full journal content to the console |
| 🔍 **Keyword/Date Search** | Case-insensitive search across all saved lines |
| 🗑️ **Confirm-Before-Delete** | Deletion requires explicit `yes` confirmation |
| 🖥️ **CLI Interface** | Simple, clean text-based menu for user interaction |
| ⚠️ **Exception Handling** | Catches `FileNotFoundError`, `PermissionError`, and generic errors |
| 🧱 **OOP Design** | All logic encapsulated inside a `JournalManager` class |

---

## 🏗️ Project Structure

```
📦 personal-journal-manager/
│
├── 📄 project-6.py          ← Main Python script (entry point)
├── 📄 journal.txt           ← Auto-generated journal data file
│
└── 📄 README.md             ← Project documentation
```

---

## 🔄 Project Workflow

```
Program Start
      │
      ▼
┌─────────────────────────────┐
│  Create journal.txt (x)     │  ← Skips if file already exists
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────┐
│   Display Main Menu         │  ← Options: Add / View / Search / Delete / Exit
└────────────┬────────────────┘
             │
   ┌─────┬───┴───┬─────┐
   ▼     ▼       ▼     ▼
┌─────┐┌─────┐┌──────┐┌────────┐
│ Add ││View ││Search││ Delete │
│  1  ││  2  ││  3   ││   4    │
└──┬──┘└──┬──┘└──┬───┘└───┬────┘
   │      │      │        │
   ▼      ▼      ▼        ▼
┌─────────────────────────────┐
│   Print Output to Console   │
└────────────┬────────────────┘
             │
             ▼
     Loop Back to Menu
             │
      (Choice: 5) Exit ✅
```

---

## 🗂️ Class & Method Breakdown

### 📝 1. `JournalManager` Class

> Encapsulates all journal operations, keeping the file name and logic together.

**Logic:**
```python
class JournalManager:
    def __init__(self):
        self.filename = "journal.txt"
```

---

### 📄 2. `create_file()` — File Creation (`x` mode)

> Creates the journal file only if it doesn't already exist.

```python
def create_file(self):
    try:
        with open(self.filename, "x"):
            print("Journal File Created!")
    except FileExistsError:
        pass
```

---

### ➕ 3. `add_entry()` — Append Mode (`a` mode)

> Timestamps and appends a new entry without overwriting existing data.

```python
def add_entry(self):
    entry = input("Enter Journal Entry: ")
    date = datetime.now().strftime("%d-%m-%Y")
    with open(self.filename, "a") as file:
        file.write(date + " : " + entry + "\n")
```

---

### 👀 4. `view_entries()` — Read Mode (`r` mode)

> Reads and prints the full contents of the journal file.

```python
def view_entries(self):
    with open(self.filename, "r") as file:
        data = file.read()
        print(data if data else "No Entries Found!")
```

---

### 🔍 5. `search_entry()` — Line-by-Line Search

> Iterates over each line and matches a case-insensitive keyword or date.

```python
def search_entry(self):
    word = input("Enter Keyword or Date: ")
    with open(self.filename, "r") as file:
        for line in file:
            if word.lower() in line.lower():
                print(line)
```

---

### 🗑️ 6. `delete_entries()` — Write Mode (`w` mode)

> Clears the file content after explicit user confirmation.

```python
def delete_entries(self):
    choice = input("Delete All Entries? (yes/no): ")
    if choice.lower() == "yes":
        with open(self.filename, "w") as file:
            pass
```

**Key Concepts Used:**

| Concept | Detail |
|---------|--------|
| 📂 File Modes | `x`, `a`, `r`, `w` used for distinct operations |
| 🧱 OOP | Class-based structure with encapsulated methods |
| 🛡️ Exception Handling | `try-except` blocks for safe file operations |
| 🕒 `datetime` Module | Auto-generates entry timestamps |
| 🔁 `while True` Loop | Persistent menu until user exits |

---

## 🛠️ Tech Stack

| Tool | Version | Purpose |
|------|---------|---------|
| 🐍 **Python** | 3.8+ | Core programming language |
| 📂 **os module** | Built-in | Operating system interaction |
| 🕒 **datetime module** | Built-in | Timestamping journal entries |
| 🧱 **OOP (Classes)** | Built-in | Encapsulating journal logic |
| 🛡️ **try-except** | Built-in | Exception handling for file I/O |
| 🖨️ **print() / input()** | Built-in | Console I/O and user interaction |

---

## 📈 Results & Insights

After running the program, the following outputs are produced:

- ✅ **Persistent Journal File** — `journal.txt` created automatically on first run
- 📝 **Timestamped Entries** — Every entry is saved with the current date
- 🔍 **Reliable Search** — Case-insensitive matching across keyword or date
- 🗑️ **Safe Deletion** — Entries are only cleared after explicit confirmation
- 🔁 **Persistent Menu** — Program loops back after every task until manually exited
- ⚠️ **Error Feedback** — Missing file or permission issues are caught gracefully

---

## 🏆 Advantages

| Advantage | Detail |
|-----------|--------|
| 🎓 **Beginner Friendly** | Combines file handling, OOP, and exception handling in one project |
| 🔄 **Reusability** | `JournalManager` class can be imported and reused elsewhere |
| 📚 **Educational** | Reinforces all core file modes: `x`, `a`, `r`, `w` |
| 🖥️ **No Dependencies** | Runs with pure Python — no external libraries needed |
| ⚡ **Lightweight** | Single-file script, instantly runnable from any terminal |
| 🧪 **Extensible** | Easy to add features like edit entry, export to PDF, or entry tagging |
| 📖 **Readable Code** | Clear method-per-feature structure makes logic easy to follow |
| 🛡️ **Input Safety** | File and permission errors are caught and reported |

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for full details.

```
MIT License — Free to use, modify, and distribute with attribution.
```

---

## 👤 Author

<div align="center">

### Ayush Isamaliya

[![GitHub](https://img.shields.io/badge/GitHub-yourhandle-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/isamaliya16)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ayush-isamaliya-686533312/)

> *"Every entry starts with a single line — just like every program starts with a single thought."*

**🎓 Role:** Junior Python Developer | Programming Enthusiast \
**📍 Location:** India\
**🛠️ Skills:** Python · File Handling · OOP · CLI Applications · Logic Building

</div>

---

## 🔗 Project Resources

- 📁 [Project Resource 1](https://drive.google.com/file/d/1sWK3M5X3MxpXei85UG2optQ89K-0SI6T/view?usp=sharing)
- 📁 [Project Resource 2](https://drive.google.com/file/d/1X109dXFLyAuhz9e6H3VlfYFu4wvNYf8F/view?usp=sharing)

---

<div align="center">

---

*Made with ❤️ and ☕ — Last updated: 19 July, 2026*

</div>
