# Python Development Task List — Solutions

All 9 tasks are implemented in separate folders, organised by level.

---

## 📁 Folder Structure

```
codveda/
├── level1_basic/
│   ├── task1_calculator/       calculator.py
│   ├── task2_number_guessing/  number_guessing.py
│   └── task3_word_counter/     word_counter.py
│
├── level2_intermediate/
│   ├── task1_todo_list/        todo.py  +  tasks.json (auto-created)
│   ├── task2_data_scraper/     scraper.py
│   └── task3_api_integration/  weather.py
│
└── level3_advanced/
    ├── task1_django_blog/      Full Django web app  (see its own README.md)
    ├── task2_encryption/       encrypt_decrypt.py
    └── task3_nqueens/          nqueens.py
```

---

## Level 1 — Basic Python

### Task 1 · Simple Calculator
**File:** `level1_basic/task1_calculator/calculator.py`

Interactive menu-driven calculator with +, −, ×, ÷.
Handles division-by-zero and non-numeric input gracefully.

```bash
python3 level1_basic/task1_calculator/calculator.py
```

---

### Task 2 · Number Guessing Game
**File:** `level1_basic/task2_number_guessing/number_guessing.py`

The program picks a random number 1-100; the user has 7 attempts.
After each wrong guess it says "Too high" or "Too low".

```bash
python3 level1_basic/task2_number_guessing/number_guessing.py
```

---

### Task 3 · Word Counter
**File:** `level1_basic/task3_word_counter/word_counter.py`

Reads any `.txt` file and reports the total word count + top-10
most frequent words.

```bash
python3 level1_basic/task3_word_counter/word_counter.py
# When prompted, enter a path like: /path/to/file.txt
```

---

## Level 2 — Intermediate Python

### Task 1 · To-Do List Application
**File:** `level2_intermediate/task1_todo_list/todo.py`

CLI to-do manager: add / view / mark done / delete tasks.
Tasks are saved to `tasks.json` and survive between sessions.

```bash
python3 level2_intermediate/task1_todo_list/todo.py
```

---

### Task 2 · Data Scraper
**File:** `level2_intermediate/task2_data_scraper/scraper.py`

Scrapes the top headlines from Hacker News and saves them to a
timestamped CSV file. Uses `requests` + `BeautifulSoup`.

```bash
pip install requests beautifulsoup4
python3 level2_intermediate/task2_data_scraper/scraper.py
```

---

### Task 3 · API Integration — Weather Checker
**File:** `level2_intermediate/task3_api_integration/weather.py`

Enter any city name and get live weather data (temperature,
humidity, wind, condition) via the free Open-Meteo API.
**No API key required.**

```bash
pip install requests
python3 level2_intermediate/task3_api_integration/weather.py
```

---

## Level 3 — Advanced Python

### Task 1 · Django Blog Web App
**Folder:** `level3_advanced/task1_django_blog/`

Full CRUD blog: list, read, create, edit, delete posts.
Login/logout, author-only permissions, pagination, Django admin.

```bash
cd level3_advanced/task1_django_blog
pip install django
python3 manage.py migrate
python3 create_sample_data.py    # creates admin/admin123 + 3 sample posts
python3 manage.py runserver
# Open: http://127.0.0.1:8000/
```

---

### Task 2 · File Encryption / Decryption
**File:** `level3_advanced/task2_encryption/encrypt_decrypt.py`

Two algorithms:
- **Caesar Cipher** — educational character-shift (no dependencies)
- **Fernet AES** — cryptographically secure symmetric encryption

```bash
pip install cryptography      # needed only for Fernet
python3 level3_advanced/task2_encryption/encrypt_decrypt.py
```

---

### Task 3 · N-Queens Problem Solver
**File:** `level3_advanced/task3_nqueens/nqueens.py`

Finds **all** solutions to the N-Queens problem using recursive
backtracking. Prints boards visually with Q / . symbols.

```bash
python3 level3_advanced/task3_nqueens/nqueens.py
# Enter N (try 8 for the classic problem → 92 solutions)
```
