# 🐍 Python Programming: From Basics to OOP, Threads & Databases

A complete collection of **Python practice programs** written while learning Python step by step, from **variables and loops** to **object-oriented programming**, **exception handling**, **multithreading**, **file handling**, and **database programming** with SQLite and MySQL. It also includes **assignments** and common **string interview programs**.

> 🎯 Every script is short, focused on one concept, and uses real-world examples like students, bank accounts, payments, and AI chatbots.

---

## 📚 Table of Contents

1. [Python Basics](#1-python-basics)
2. [Operators & Control Flow](#2-operators--control-flow)
3. [Data Structures](#3-data-structures)
4. [Functions](#4-functions)
5. [Modules](#5-modules)
6. [Object-Oriented Programming](#6-object-oriented-programming-oop)
7. [Exception Handling](#7-exception-handling)
8. [File Handling & JSON](#8-file-handling--json)
9. [Multithreading](#9-multithreading)
10. [Database Programming](#10-database-programming)
11. [String Programs](#11-string-programs)
12. [Assignments](#12-assignments)

---

## 1. Python Basics

| Script | Topic |
|--------|-------|
| `welcome.py` | First Python program |
| `demo.py` | Adding two numbers |
| `keywords.py` | Python keywords (`keyword.kwlist`, `iskeyword()`) |
| `variables.py` | Variables, multiple assignment, swapping, data types, memory size |
| `literals.py` | Integer, float, string, boolean, None, and collection literals |
| `read_input.py` | Reading user input with `input()` |
| `typecast.py` | Implicit and explicit type casting (`int()`, `list()`, `tuple()`, `set()`, `dict()`) |

---

## 2. Operators & Control Flow

| Script | Topic |
|--------|-------|
| `operators_ex.py` | Arithmetic, assignment, comparison, and logical operators |
| `if_demo.py` | `if` / `elif` / `else`, nested conditions (voting, grades, withdrawal) |
| `for_loop.py` | `for` loops with `range()`, lists, strings, tuples, sets, and dictionaries |
| `while_loop.py` | `while` loop |
| `jump_stmt.py` | `break` and `continue` with real examples |
| `Atm_demo.py` | 🏧 **Mini project**: ATM menu (check balance, deposit, withdraw) |

---

## 3. Data Structures

| Script | Topic |
|--------|-------|
| `list_demo.py` | Lists: indexing, slicing, and list methods |
| `tuple-demo.py` | Tuples: packing, unpacking, `len()`, `max()`, `min()`, `sum()`, `sorted()` |
| `set_demo.py` | Sets: `add()`, `update()`, `remove()`, `discard()`, `pop()`, set operations |
| `Dictionary_Demo.py` | Dictionaries: `get()`, `keys()`, `values()`, `items()`, `update()`, `pop()` |
| `string_demo.py` | Strings: indexing, slicing, immutability, and string methods |

---

## 4. Functions

| Script | Topic |
|--------|-------|
| `functions_demo.py` | Defining functions, parameters, return values |
| `arg.py` | Variable-length arguments (`*args`) |
| `function_variables.py` | Local and global variables, the `global` keyword |
| `nested_function.py` | Nested functions, with a 🧾 student fee receipt example |

---

## 5. Modules

| Script | Topic |
|--------|-------|
| `calculator.py` | A custom module with `add()`, `sub()`, `mul()`, `div()` |
| `calculator1.py` | Importing a custom module (`import ... as`, `from ... import`) |
| `modules_demo.py` | Built-in modules: `math`, `random`, `datetime`, `os`, `sys` |
| `external_modules.py` | An external module: line and bar charts with **Matplotlib** |

---

## 6. Object-Oriented Programming (OOP)

### 🏗️ Classes & Objects

| Script | Topic |
|--------|-------|
| `class_demo.py` | Creating classes and objects |
| `constutor.py` | Constructors (`__init__`) with and without parameters |
| `instance_variable.py` | Instance variables |
| `instance_methods.py` | Instance methods |
| `cls_variable.py` | Class variables |
| `method_static.py` | Static methods (`@staticmethod`) |
| `super_function_demo.py` | Calling the parent constructor with `super()` |

### 🧬 Inheritance

| Script | Type |
|--------|------|
| `Inheritance.py` | Single inheritance, with a 🤖 chatbot example |
| `Multilevel_inheritance.py` | Multilevel (GrandParent → Parent → Child) |
| `Hierarchical_inheritance.py` | Hierarchical (one parent, many children) |
| `multiple_inheritance.py` | Multiple (child of Father and Mother) and method resolution order |
| `Hybrid_inheritance.py` | Hybrid (a diamond structure) |

### 🎭 Polymorphism, Abstraction & Encapsulation

| Script | Topic |
|--------|-------|
| `Polymorphism.py` | Polymorphism with Dog and Cat (duck typing) |
| `polymorphism_makepayment_Demo.py` | 💳 Payment methods: UPI, credit card, debit card, cash |
| `Method_Overriding.py` | Method overriding, with 🤖 OpenAI and Gemini model examples |
| `Method_Overloading.py` | Why Python doesn't support classic method overloading |
| `Abstraction.py` | Abstract classes with `ABC` and `@abstractmethod` (payments) |
| `Encapsulation.py` | Private variables (`__balance`), getters and setters (bank account) |

---

## 7. Exception Handling

| Script | Topic |
|--------|-------|
| `Ex-handling.py` | Common errors: `ZeroDivisionError`, `ValueError`, `TypeError`, `IndexError`, `KeyError`, `FileNotFoundError`, `NameError`, `AttributeError`, `ImportError` |
| `try_except_handling.py` | `try` / `except`, handling several exception types |
| `ex-handling2.py` | `else`, `finally`, `raise`, and custom exceptions |

> ⚠️ `Ex-handling.py` **demonstrates errors on purpose**. It stops at the first error, so comment out the earlier examples to see each of the later ones.

---

## 8. File Handling & JSON

| Script | Topic |
|--------|-------|
| `File_Handling.py` | Writing files with `write()` and `writelines()` |
| `File_Handling2.py` | `with open()`, reading, checking whether a file exists, deleting, renaming, creating folders |
| `json_demo.py` | `json.dumps()`, `json.loads()`, `json.dump()`, `json.load()` |

---

## 9. Multithreading

| Script | Topic |
|--------|-------|
| `Threads_Demo.py` | Creating threads with functions and by extending `threading.Thread` |
| `Race_Condition_Multithreading.py` | ⚠️ A **race condition**: two customers withdraw at the same time and the balance goes wrong |
| `threads_Locking.py` | 🔒 Fixing it with `lock.acquire()` / `lock.release()` |
| `Lockwith_demo.py` | 🔒 A cleaner fix with `with lock:` |

> 💡 Run the race condition script, then the locking scripts, to see the difference: without a lock, **both** ₹700 withdrawals from a ₹1,000 balance succeed!

---

## 10. Database Programming

### 🗃️ SQLite (no setup needed)

| Script | Operation |
|--------|-----------|
| `Create_DB_Table.py` | Create the `students` table in `student.db` |
| `Insert_Student_DB.py` | Insert a student (from user input) |
| `Fetch_Students_DB.py` | Fetch all students |
| `Fetch_Specific_StudentDB.py` | Fetch a student by ID |

Run them **in this order**: create → insert → fetch.

### 🐬 MySQL: Student Management System (`Python_Mysql.py`)

A complete **menu-driven CRUD application**:

```
1. Add Student       4. Update Student
2. View All Students 5. Delete Student
3. View Student by ID 6. Exit
```

Features: error handling, input validation, delete confirmation, and **parameterized queries** to prevent SQL injection.

---

## 11. String Programs

Common string programs from coding interviews, in the `String programs/` folder:

| Script | Problem |
|--------|---------|
| `Reverse_string.py` | Reverse a string (slicing and `reversed()`) |
| `reverse_eachword.py` | Reverse each word in a sentence |
| `palindrome.py` | Check whether a string is a palindrome |
| `Anagram.py` | Check whether two strings are anagrams |
| `count_vowel_consonants.py` | Count vowels and consonants |
| `occurence_character.py` | Count how often each character appears (`Counter` and a dictionary comprehension) |
| `remove duplicate character in string.py` | Remove duplicate characters |
| `Non-Repeated Character.py` | Find the first non-repeated character |
| `most repeated character.py` | Find a repeated character |

---

## 12. Assignments

| Script | Exercises |
|--------|-----------|
| `assignment1.py` | Greeting, sum of two numbers, area of a rectangle, swapping variables |
| `assignment2.py` | Even or odd, largest of two or three numbers, voting eligibility, and more conditionals |
| `assignment3.py` | Number sequences, multiplication tables, sums, even and odd numbers, counting with loops |

---

## 🛠️ Tech Stack

| Tool | Used in |
|------|---------|
| [Python 3](https://www.python.org/) | All scripts |
| `threading` | Multithreading scripts |
| `sqlite3` (built in) | SQLite database scripts |
| [mysql-connector-python](https://pypi.org/project/mysql-connector-python/) | `Python_Mysql.py` |
| [Matplotlib](https://matplotlib.org/) | `external_modules.py` |

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/PythonProject.git
cd PythonProject
```

### 2. Install the external packages (only needed for a few scripts)

```bash
pip install matplotlib mysql-connector-python
```

> Most scripts use **only built-in Python** and need no installation.

### 3. Run any script

```bash
python variables.py
python Atm_demo.py
python "String programs/palindrome.py"
```

> 💡 Put file names that contain spaces in **quotes**.

### 🐬 MySQL Setup (for `Python_Mysql.py` only)

1. Install and start MySQL Server.
2. Create the database:
   ```sql
   CREATE DATABASE student;
   ```
3. Update the connection details in `get_connection()`:
   ```python
   connection = mysql.connector.connect(
       host="127.0.0.1",
       port="3306",
       user="root",
       passwd="your_mysql_password",
       database="student"
   )
   ```
4. Run it:
   ```bash
   python Python_Mysql.py
   ```

---

## 🗺️ Suggested Learning Path

```
Basics → Operators & Control Flow → Data Structures → Functions → Modules
   → OOP → Exception Handling → File Handling → Multithreading → Databases
```

Practice with the **assignments** and **string programs** along the way!

---

## 🤝 Contributing

Contributions are welcome! Feel free to add new examples or exercises and open a pull request.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

⭐ If this repo helped you learn Python, give it a star!
