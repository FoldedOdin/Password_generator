# Task 3 - Password Generator (CLI)

## Features
- Generates secure random passwords using `secrets`.
- Supports 3 complexity levels.
- Enforces password length from 8 to 64.
- Guarantees at least one character from each selected character group.
- Supports repeated generation in one session.

## Requirements
- Python 3.13 or newer

## Run
```bash
cd task3_password_generator
python main.py
```

## Run tests
```bash
cd task3_password_generator
python -m unittest discover -s tests -p "test_*.py"
```

## Sample usage
```text
Password Generator
Enter password length (8-64): 12
Choose complexity (1/2/3): 3
Generated password: A9f!m2Q#x1z$
```
