# Password Generator (UI)

## Features
- Generates secure random passwords using `secrets`.
- Desktop UI built with `tkinter`.
- Toggle buttons for lowercase, uppercase, digits, and symbols.
- Show/hide password toggle button.
- Enforces password length from 8 to 64.
- Guarantees at least one character from each selected character group.
- Keeps generation history in the app window.
- One-click copy to clipboard.

## Requirements
- Python 3.13 or newer

## Run
```bash
cd Password_generator
python main.py
```

## Run tests
```bash
cd Password_generator
python -m unittest discover -s tests -p "test_*.py"
```

## Usage
1. Set password length (8-64).
2. Toggle character groups you want to include.
3. Click **Generate Password**.
4. Optionally use **Show Password**, **Copy**, or **Clear History**.
