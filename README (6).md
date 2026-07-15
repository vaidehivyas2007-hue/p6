<div align="center">

# -- ! Personal Journal Manager ! --
### *File-Based Console Journal with Add, View, Search & Delete*

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![OOP](https://img.shields.io/badge/OOP-Class%20Based-FF6F00?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FileIO](https://img.shields.io/badge/File%20I%2FO-Read%2FWrite%2FAppend-4CAF50?style=for-the-badge&logo=windowsterminal&logoColor=white)](https://www.python.org/)
[![Console](https://img.shields.io/badge/Console-Interactive%20CLI-9C27B0?style=for-the-badge&logo=windowsterminal&logoColor=white)](https://www.python.org/)

<br/>

> *"A journal is a mirror of the mind — every entry, a reflection saved in time."*

</div>

---

## 📋 Table of Contents

- [📌 Overview](#-overview)
- [🎯 Problem Statement](#-problem-statement)
- [✨ Key Features](#-key-features)
- [🏗️ Project Structure](#️-project-structure)
- [🔄 Project Workflow](#-project-workflow)
- [📖 Part A — Core Class Design](#-part-a--core-class-design)
- [🗂️ Part B — File Operations Breakdown](#️-part-b--file-operations-breakdown)
- [🛠️ Tech Stack](#️-tech-stack)
- [📈 Results & Insights](#-results--insights)
- [🏆 Advantages](#-advantages)
- [📄 License](#-license)
- [👤 Author](#-author)
- [🙏 Acknowledgements](#-acknowledgements)
- [🔗 Project Links](#-project-links)

---

## 📌 Overview

The **Personal Journal Manager** is a beginner-friendly, interactive Python console application built around a clean **object-oriented design**. It allows users to record daily thoughts, view past entries, search through them by keyword or date, and clear the journal entirely — all backed by simple text-file storage.

This project is designed to:
- Strengthen understanding of **Object-Oriented Programming** using classes and methods
- Practice **file handling** in different modes (`x`, `a`, `r`, `w`)
- Apply **exception handling** to gracefully manage missing files or errors
- Build a persistent, menu-driven CLI application

---

## 🎯 Problem Statement

> **Objective:** Build a console-based journal application that stores entries in a text file and lets the user manage them interactively.

You are building a simple personal journaling utility. The program must let a user add dated entries, view them, search by keyword or date, and delete everything if desired — all through a persistent menu loop backed by file storage.

| 📂 Feature | 📄 Type | 🔍 Description |
|------------|---------|----------------|
| Journal Manager | Class | Encapsulates all journal operations |
| Add Entry | File Write (append) | Saves a timestamped entry to file |
| View Entries | File Read | Displays all saved entries |
| Search Entry | File Read + Filter | Finds entries matching a keyword/date |
| Delete Entries | File Write (overwrite) | Clears the journal file completely |

The goal is to demonstrate **practical file handling and OOP fundamentals** through a clean, menu-driven interactive program.

---

## ✨ Key Features

| Feature | Description |
|--------|-------------|
| 🏛️ **Class-Based Design** | All logic encapsulated inside a `JournalManager` class |
| 🔁 **Infinite Menu Loop** | Program runs continuously until user selects Exit |
| 📝 **Timestamped Entries** | Each entry auto-tagged with the current date (`dd-mm-yyyy`) |
| 👀 **View All Entries** | Reads and displays the full journal content |
| 🔍 **Keyword/Date Search** | Case-insensitive search across all saved lines |
| 🗑️ **Bulk Delete** | Confirms before wiping all entries with a `yes/no` prompt |
| 🛡️ **Exception Handling** | Handles `FileExistsError` and `FileNotFoundError` gracefully |
| ✅ **Auto File Creation** | Journal file is created automatically on first run |

---

## 🏗️ Project Structure

```
📦 personal-journal-manager/
│
├── 📄 project-6.py          ← Main Python script (entry point)
├── 📄 journal.txt            ← Auto-generated journal storage file
│
└── 📄 README.md              ← Project documentation
```

---

## 🔄 Project Workflow

```
Program Start
      │
      ▼
┌─────────────────────────────┐
│   Create journal.txt (x)    │  ← Skipped silently if it already exists
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────┐
│   Display Main Menu         │  ← Options: Add / View / Search / Delete / Exit
└────────────┬────────────────┘
             │
     ┌───────┼────────┬────────────┐
     ▼       ▼        ▼            ▼
┌────────┐ ┌──────┐ ┌────────┐ ┌──────────┐
│Choice:1│ │Choice│ │Choice:3│ │ Choice:4 │
│  Add   │ │  :2  │ │ Search │ │  Delete  │
│ Entry  │ │ View │ │ Entry  │ │  Entries │
└───┬────┘ └──┬───┘ └───┬────┘ └────┬─────┘
    │         │         │           │
    ▼         ▼         ▼           ▼
┌─────────────────────────────────────┐
│      Print Result to Console        │
└────────────────┬─────────────────────┘
                 │
                 ▼
         Loop Back to Menu
                 │
          (Choice: 5) Exit ✅
```

---

## 📖 Part A — Core Class Design

### 📝 1. Why Object-Oriented Design?

Wrapping the journal logic inside a `JournalManager` class keeps related behavior — creating, adding, viewing, searching, and deleting entries — grouped together under a single object (`journal`). This makes the code easier to extend, test, and reuse compared to a purely procedural script.

**Class Skeleton:**
```python
class JournalManager:
    def __init__(self):
        self.filename = "journal.txt"

    def create_file(self): ...
    def add_entry(self): ...
    def view_entries(self): ...
    def search_entry(self): ...
    def delete_entries(self): ...
```

---

## 🗂️ Part B — File Operations Breakdown

### 📄 2. Create File — `x` mode

> Creates `journal.txt` only if it doesn't already exist; silently ignores the error if it does.

```python
def create_file(self):
    try:
        with open(self.filename, "x"):
            print("Journal File Created!")
    except FileExistsError:
        pass
```

---

### ➕ 3. Add Entry — `a` mode

> Appends a new line containing the current date and the user's entry text.

```python
def add_entry(self):
    entry = input("Enter Journal Entry: ")
    date = datetime.now().strftime("%d-%m-%Y")

    with open(self.filename, "a") as file:
        file.write(date + " : " + entry + "\n")
```

**Sample Output:**
```
Enter Journal Entry: Finished the README project
Entry Added Successfully!
```

---

### 👀 4. View Entries — `r` mode

> Reads the entire file and prints it, or reports that no entries exist yet.

```python
def view_entries(self):
    with open(self.filename, "r") as file:
        data = file.read()
        if data == "":
            print("No Entries Found!")
        else:
            print(data)
```

---

### 🔍 5. Search Entry — `r` mode + Line Filtering

> Iterates line by line, performing a case-insensitive match against a keyword or date.

```python
def search_entry(self):
    word = input("Enter Keyword or Date: ")
    found = False

    with open(self.filename, "r") as file:
        for line in file:
            if word.lower() in line.lower():
                print(line)
                found = True

    if not found:
        print("Entry Not Found!")
```

**Key Concepts Used:**

| Concept | Detail |
|---------|--------|
| 🔁 Line-by-line iteration | Efficient search without loading extra structures |
| 🔡 `.lower()` comparison | Case-insensitive keyword/date matching |
| 🚩 Boolean flag (`found`) | Tracks whether any match was located |

---

### 🗑️ 6. Delete All Entries — `w` mode

> Confirms intent before truncating the file, permanently clearing all saved entries.

```python
def delete_entries(self):
    choice = input("Delete All Entries? (yes/no): ")
    if choice.lower() == "yes":
        with open(self.filename, "w") as file:
            pass
        print("All Entries Deleted!")
    else:
        print("Delete Cancelled!")
```

---

## 🛠️ Tech Stack

| Tool | Version | Purpose |
|------|---------|---------|
| 🐍 **Python** | 3.8+ | Core programming language |
| 🏛️ **OOP (Classes)** | Built-in | Encapsulating journal logic |
| 📁 **File Handling** | Built-in | `x`, `a`, `r`, `w` modes for persistence |
| 🕒 **datetime module** | Built-in | Timestamping each journal entry |
| 🛡️ **Exception Handling** | Built-in | `try/except` for robust file operations |
| 🖨️ **print() / input()** | Built-in | Console I/O and user interaction |

---

## 📈 Results & Insights

After running the program, the following outcomes are produced:

- ✅ **Persistent Storage** — Entries survive across program runs via `journal.txt`
- 📝 **Dated Entries** — Every entry is timestamped automatically
- 🔍 **Flexible Search** — Keyword or date-based lookup across all entries
- 🗑️ **Safe Deletion** — Requires explicit confirmation before wiping data
- 🔁 **Persistent Menu** — Program loops back after every task until manually exited
- ⚠️ **Error Feedback** — Missing files and invalid choices are handled cleanly

---

## 🏆 Advantages

| Advantage | Detail |
|-----------|--------|
| 🎓 **Beginner Friendly** | Combines OOP, file I/O, and exception handling in one project |
| 🏛️ **Encapsulated Logic** | All journal behavior lives inside a single reusable class |
| 📚 **Educational** | Demonstrates real file mode usage (`x`, `a`, `r`, `w`) |
| 🖥️ **No Dependencies** | Runs with pure Python — no external libraries needed |
| ⚡ **Lightweight** | Single-file script, instantly runnable from any terminal |
| 🧪 **Extensible** | Easy to add features like edit-entry, export-to-PDF, or tagging |
| 📖 **Readable Code** | Clear method-per-feature structure makes logic easy to follow |
| 🛡️ **Fault Tolerant** | Handles missing files and unexpected errors without crashing |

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

> *"Every entry tells a story — code the pages, and let the journal keep them."*

**🎓 Role:** Junior Python Developer | Programming Enthusiast \
**📍 Location:** India\
**🛠️ Skills:** Python · OOP · File Handling · CLI Applications · Logic Building

</div>

---

## 🙏 Acknowledgements

Special thanks to the following resources and communities that made this project possible:

- 📚 [Python Official Docs](https://docs.python.org/3/) — Official Python language reference
- 📁 [Real Python — File I/O](https://realpython.com/read-write-files-python/) — In-depth file handling tutorials
- 🏛️ [Real Python — OOP](https://realpython.com/python3-object-oriented-programming/) — Object-oriented programming guide
- 🕒 [Python datetime Docs](https://docs.python.org/3/library/datetime.html) — Working with dates and times
- 🖥️ [W3Schools Python](https://www.w3schools.com/python/) — Beginner Python reference
- 💬 [Stack Overflow Community](https://stackoverflow.com/) — Problem-solving support
- 📖 [Kaggle Learn](https://www.kaggle.com/learn) — Python and programming courses

---

## 🔗 Project Links

- 📁 [Project Resource 1](https://drive.google.com/file/d/1sWK3M5X3MxpXei85UG2optQ89K-0SI6T/view?usp=sharing)
- 📁 [Project Resource 2](https://drive.google.com/file/d/1X109dXFLyAuhz9e6H3VlfYFu4wvNYf8F/view?usp=sharing)

---

<div align="center">

---

*Made with ❤️ and ☕ — Last updated: 15 July, 2026*

</div>
