# Python Homework 05 — Functional Programming & Built-in Modules

## Description

This repository contains solutions for Homework Topic 8.

The tasks demonstrate:
- recursion and memoization (closures)
- higher-order functions
- generators
- functional programming style
- decorators for error handling
- log file analysis
- CLI console assistant bot
- usage of external libraries (`rich`)

---

## Task 1 — Fibonacci with caching (closure)

### Description
Implementation of Fibonacci numbers using recursion and caching inside a closure for performance optimization.

### Example usage

```python
fib = caching_fibonacci()

print(fib(10))  # 55
print(fib(15))  # 610
```

---

## Task 2 — Generator numbers & total income

### Description

Extracts floating-point numbers from text and calculates total sum using a generator.

### Example usage

```python
text = "Income 100.01 and 27.45 and 324.00"
total = sum_profit(text, generator_numbers)

print(total)
```

---

## Task 3 — Log file analyzer (Rich formatting)

### Description

CLI tool for analyzing log files with formatted output using the `rich` library.

Features:

* parse log file
* filter logs by level
* count log levels
* display formatted table

---

### Installation

```bash
pip install rich
```

or

```bash
pip install -r requirements.txt
```

---

### Run

```bash
python3 main.py logfile.log
```

Filter by log level:

```bash
python3 main.py logfile.log error
```

---

### Output example

```
Level        | Count
-------------|------
INFO         | 4
DEBUG        | 3
ERROR        | 2
WARNING      | 1
```

---

## Task 4 — Console assistant bot

### Description

Console assistant bot for managing contacts with full error handling using decorators.

### Features

* add contact
* change contact
* show phone
* show all contacts
* graceful error handling via decorator

---

### Commands

* add name phone
* change name phone
* phone name
* all
* hello
* exit / close

---

### Example usage

```
Enter a command: add Bob 12345
Contact added.

Enter a command: phone Bob
12345

Enter a command: all
Bob: 12345
```

---

### Error handling

All input errors are handled using `input_error` decorator:

* ValueError → missing arguments
* KeyError → contact not found
* IndexError → missing required input

Example messages:

* Give me name and phone please.
* Contact was not found.
* Give me the name please.
